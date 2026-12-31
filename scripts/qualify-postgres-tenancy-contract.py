#!/usr/bin/env python3
"""Disposable PostgreSQL conformance fixture. Never accepts a database URL."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import secrets
import shutil
import socket
import subprocess
import sys
import tempfile


HOST = '127.0.0.1'
PRODUCTS = {'skillstore_fixture': 'skillstore_runtime', 'router_fixture': 'router_runtime'}
ADMIN = 'fixture_admin'
DATABASE = 'contract_fixture'
RESTORED = 'contract_restored'
TOOLS = ('initdb', 'pg_ctl', 'postgres', 'psql', 'pg_dump', 'pg_restore')


def ensure(condition, label):
    if not condition:
        raise RuntimeError(f'FAIL: {label}')
    print(f'PASS: {label}', flush=True)


def local_port():
    # Only called inside the new network namespace, with no host listeners.
    with socket.socket() as sock:
        sock.bind((HOST, 0))
        return sock.getsockname()[1]


class Fixture:
    def __init__(self, bin_dir, share_dir, root):
        self.bin = bin_dir
        self.share = share_dir
        self.root = root
        self.data = root / 'data'
        self.port = local_port()
        self.passwords = {r: secrets.token_hex(24) for r in [ADMIN, *PRODUCTS.values()]}
        self.env = {'PATH': '/usr/bin:/bin', 'HOME': str(root), 'LANG': 'C', 'LC_ALL': 'C', 'PGCONNECT_TIMEOUT': '5'}
        self.start_attempted = False

    def run(self, tool, *args, role=None, sql=None, check=True, timeout=60):
        env = dict(self.env)
        if role is not None:
            env['PGPASSWORD'] = self.passwords[role]
        result = subprocess.run([str(self.bin / tool), *map(str, args)], input=sql,
                                text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                env=env, timeout=timeout, check=False)
        if check and result.returncode:
            # Never print process input, commands, credentials or SQL error bodies.
            raise RuntimeError(f'{tool} failed (exit {result.returncode})')
        return result

    def conn(self, role, db):
        return ('--host', HOST, '--port', str(self.port), '--username', role,
                '--dbname', db, '--no-password')

    def sql(self, role, sql, db=DATABASE, check=True):
        result = self.run('psql', '-X', '-A', '-q', '-t', '--set', 'ON_ERROR_STOP=1',
                          *self.conn(role, db), role=role,
                          sql='\\set VERBOSITY verbose\nSET search_path = pg_catalog;\n' + sql,
                          check=check)
        return result.stdout.strip() if check else result

    def denied(self, role, sql, label, db=DATABASE):
        result = self.sql(role, sql, db=db, check=False)
        ensure(result.returncode != 0 and '42501' in result.stderr, label)

    def start(self):
        pw = self.root / 'init-password'
        pw.write_text(self.passwords[ADMIN] + '\n', encoding='ascii')
        pw.chmod(0o600)
        args = ['--pgdata', self.data, '--username', ADMIN,
                '--auth-host=scram-sha-256', '--auth-local=reject',
                '--pwfile', pw, '--no-locale', '--encoding=UTF8']
        if self.share:
            args.extend(['-L', self.share])
        try:
            self.run('initdb', *args)
        finally:
            pw.unlink(missing_ok=True)
        self.start_server()

    def start_server(self):
        self.start_attempted = True
        self.run('pg_ctl', '-D', self.data, '-l', self.root / 'postgres.log', '-w', '-t', 15,
                 '-o', f'-h {HOST} -p {self.port} -k \'\' -c max_connections=12', 'start')
        # Prove the connected server is the newly initialized data directory,
        # not an unrelated listener that happened to occupy the port.
        actual = self.sql(ADMIN, 'SHOW data_directory;', db='postgres')
        ensure(Path(actual).resolve() == self.data.resolve(), 'fresh isolated cluster identity')
        ensure(self.sql(ADMIN, 'SHOW listen_addresses;', db='postgres') == HOST,
               'loopback-only listener')
        ensure(self.sql(ADMIN, 'SHOW password_encryption;', db='postgres') == 'scram-sha-256',
               'SCRAM password encryption')
        print('PostgreSQL ' + self.sql(ADMIN, 'SHOW server_version;', db='postgres'), flush=True)

    def stop(self):
        if self.start_attempted:
            status = self.run('pg_ctl', '-D', self.data, 'status', check=False)
            if status.returncode == 0:
                self.run('pg_ctl', '-D', self.data, '-w', '-t', 15, 'stop', '-m', 'fast')
                status = self.run('pg_ctl', '-D', self.data, 'status', check=False)
            if status.returncode != 3:
                raise RuntimeError('fixture server stop not confirmed; private data retained')
            self.start_attempted = False

    def bootstrap(self):
        self.sql(ADMIN, f'CREATE DATABASE {DATABASE};', db='postgres')
        self.sql(ADMIN, f'REVOKE ALL ON DATABASE {DATABASE} FROM PUBLIC;')
        for schema, role in PRODUCTS.items():
            # All values are generated or fixed fixture identifiers, never user SQL.
            self.sql(ADMIN, f"CREATE ROLE {role} LOGIN NOSUPERUSER NOCREATEROLE NOCREATEDB "
                     f"NOREPLICATION NOINHERIT PASSWORD '{self.passwords[role]}';\n"
                     f'GRANT CONNECT ON DATABASE {DATABASE} TO {role};\n'
                     f'CREATE SCHEMA {schema} AUTHORIZATION {ADMIN};\n'
                     f'REVOKE ALL ON SCHEMA {schema} FROM PUBLIC;\n'
                     f'CREATE TABLE {schema}.membership (workspace text NOT NULL, principal text NOT NULL, '
                     'generation bigint NOT NULL CHECK (generation>0), active boolean NOT NULL, '
                     'PRIMARY KEY(workspace,principal));\n'
                     f'CREATE TABLE {schema}.item (workspace text NOT NULL, id text NOT NULL, '
                     'revision bigint NOT NULL CHECK(revision>0), content text NOT NULL, '
                     'PRIMARY KEY(workspace,id));\n'
                     f'GRANT USAGE ON SCHEMA {schema} TO {role};\n'
                     f'GRANT SELECT ON {schema}.membership TO {role};\n'
                     f'GRANT SELECT,INSERT,UPDATE ON {schema}.item TO {role};\n'
                     f"INSERT INTO {schema}.membership VALUES ('A','alice',1,true),('B','bob',1,true);\n"
                     f"INSERT INTO {schema}.item VALUES ('A','same',1,'A fixture'),('B','same',1,'B fixture');")
            ensure(self.sql(role, 'SELECT NOT rolsuper AND NOT rolcreatedb AND NOT rolcreaterole '
                            'AND NOT rolreplication FROM pg_roles WHERE rolname=current_user;') == 't',
                   f'{schema} runtime is non-owner, limited role')
            ensure(self.sql(role, f"SELECT pg_get_userbyid(nspowner) <> current_user FROM pg_namespace WHERE nspname='{schema}';") == 't',
                   f'{schema} runtime is not schema owner')
            ensure(self.sql(role, f"SELECT NOT has_schema_privilege(current_user,'{schema}','CREATE');") == 't',
                   f'{schema} runtime cannot create schema objects')

    @staticmethod
    def scoped_read(schema, workspace, principal, generation):
        # A real application derives these values from verified request/session
        # context; these fixture values intentionally exercise that contract.
        return (f'SELECT i.content FROM {schema}.item i JOIN {schema}.membership m '
                'ON m.workspace=i.workspace '
                f"WHERE i.workspace='{workspace}' AND i.id='same' AND m.principal='{principal}' "
                f'AND m.generation={generation} AND m.active;')

    @staticmethod
    def scoped_update(schema, workspace, principal, generation, revision, content):
        return (f'UPDATE {schema}.item i SET revision=revision+1, content=\'{content}\' '
                f"WHERE i.workspace='{workspace}' AND i.id='same' AND i.revision={revision} "
                f'AND EXISTS(SELECT 1 FROM {schema}.membership m WHERE m.workspace=i.workspace '
                f"AND m.principal='{principal}' AND m.generation={generation} AND m.active) "
                'RETURNING revision;')

    def require_revoked_context_denied(self, schema, role, revision, phase, db=DATABASE):
        # The revision matches the existing row, so CAS cannot mask missing
        # membership checks. At revocation, G2 also matches generation but is inactive.
        for generation in (1, 2):
            ensure(self.sql(role, self.scoped_read(schema, 'A', 'alice', generation), db=db) == '',
                   f'{schema} G{generation} read denied {phase}')
            update = self.scoped_update(schema, 'A', 'alice', generation, revision, 'stale fixture write')
            ensure(self.sql(role, update, db=db) == '', f'{schema} G{generation} write denied {phase}')

    def qualify(self):
        for schema, role in PRODUCTS.items():
            other = next(s for s in PRODUCTS if s != schema)
            ensure(self.sql(role, self.scoped_read(schema, 'A', 'alice', 1)) == 'A fixture',
                   f'{schema} authorized workspace A positive control')
            ensure(self.sql(role, self.scoped_read(schema, 'B', 'bob', 1)) == 'B fixture',
                   f'{schema} authorized workspace B positive control')
            ensure(self.sql(role, self.scoped_read(schema, 'B', 'alice', 1)) == '',
                   f'{schema} application membership scope excludes B for alice')
            ensure(self.sql(role, self.scoped_update(schema, 'B', 'alice', 1, 1, 'not allowed')) == '',
                   f'{schema} disallowed B write has no affected row')
            self.denied(role, f'SELECT content FROM {other}.item;', f'{schema} cross-schema read refused')
            self.denied(role, f"UPDATE {other}.item SET content='not allowed';", f'{schema} cross-schema write refused')
            self.denied(role, f'UPDATE {schema}.membership SET active=true;', f'{schema} runtime cannot modify membership')
            with ThreadPoolExecutor(max_workers=2) as workers:
                results = list(workers.map(lambda value: self.sql(role, self.scoped_update(schema, 'A', 'alice', 1, 1, value)),
                                           ['winner 1', 'winner 2']))
            ensure(sorted(results) == ['', '2'], f'{schema} competing revision writes produce one successor')
            revoked = self.sql(ADMIN, f'UPDATE {schema}.membership SET active=false,generation=2 '
                               "WHERE workspace='A' AND principal='alice' RETURNING generation,active;")
            ensure(revoked == '2|f', f'{schema} revocation establishes inactive G2')
            self.require_revoked_context_denied(schema, role, 2, 'after revocation')
            ensure(self.sql(role, self.scoped_read(schema, 'B', 'bob', 1)) == 'B fixture', f'{schema} B unchanged after A revocation')
            # Rollback control: no acknowledged update after rollback.
            self.sql(ADMIN, f"BEGIN; UPDATE {schema}.item SET content='uncommitted' WHERE workspace='B'; ROLLBACK;")
            ensure(self.sql(role, self.scoped_read(schema, 'B', 'bob', 1)) == 'B fixture', f'{schema} rollback preserves B')

    def reenroll(self):
        for schema, role in PRODUCTS.items():
            # G1 was admitted; G2 was the revoked generation. Explicit host
            # re-enrollment publishes a newer G3. Neither old context returns.
            self.sql(ADMIN, f"UPDATE {schema}.membership SET active=true,generation=3 WHERE workspace='A' AND principal='alice' AND generation=2 AND NOT active;")
            self.require_revoked_context_denied(schema, role, 2, 'after re-enrollment')
            ensure(self.sql(role, self.scoped_read(schema, 'A', 'alice', 3)) in ('winner 1', 'winner 2'),
                   f'{schema} fresh G3 sees the existing result explicitly')
            ensure(self.sql(role, self.scoped_update(schema, 'A', 'alice', 3, 2, 'fresh G3 fixture')) == '3',
                   f'{schema} freshly admitted G3 can perform one new guarded revision')
            ensure(self.sql(role, self.scoped_read(schema, 'B', 'bob', 1)) == 'B fixture',
                   f'{schema} B unchanged after A re-enrollment')

    def snapshot(self, db):
        # Ordered, fixture-only summary of metadata and application data.
        return tuple(self.sql(ADMIN, f'SELECT workspace,principal,generation,active FROM {schema}.membership ORDER BY 1,2; '
                              f'SELECT workspace,id,revision,content FROM {schema}.item ORDER BY 1,2;', db=db)
                     for schema in PRODUCTS)

    def restart(self):
        expected = self.snapshot(DATABASE)
        self.stop()
        self.start_server()
        ensure(self.snapshot(DATABASE) == expected, 'restart preserves fixture membership and revisions')
        for schema, role in PRODUCTS.items():
            self.require_revoked_context_denied(schema, role, 3, 'after restart')
            ensure(self.sql(role, self.scoped_read(schema, 'A', 'alice', 3)) == 'fresh G3 fixture',
                   f'{schema} restart preserves fresh G3 positive control')
            ensure(self.sql(role, self.scoped_read(schema, 'B', 'bob', 1)) == 'B fixture',
                   f'{schema} restart keeps B positive control')
        ensure(self.snapshot(DATABASE) == expected, 'restart denial checks leave fixture state unchanged')

    def restore(self):
        expected = self.snapshot(DATABASE)
        dump = self.root / 'fixture.dump'
        self.run('pg_dump', '--format=custom', '--file', dump, *self.conn(ADMIN, DATABASE), role=ADMIN)
        self.sql(ADMIN, f'CREATE DATABASE {RESTORED};', db='postgres')
        self.sql(ADMIN, f'REVOKE ALL ON DATABASE {RESTORED} FROM PUBLIC;', db=RESTORED)
        for role in PRODUCTS.values():
            self.sql(ADMIN, f'GRANT CONNECT ON DATABASE {RESTORED} TO {role};', db=RESTORED)
        self.run('pg_restore', '--exit-on-error', *self.conn(ADMIN, RESTORED), dump, role=ADMIN)
        ensure(self.snapshot(RESTORED) == expected, 'restored fixture metadata and revisions exact')
        for schema, role in PRODUCTS.items():
            other = next(s for s in PRODUCTS if s != schema)
            self.denied(role, f'SELECT content FROM {other}.item;', f'{schema} restored cross-schema read refused', db=RESTORED)
            self.denied(role, f"UPDATE {other}.item SET content='not allowed';", f'{schema} restored cross-schema write refused', db=RESTORED)
            self.require_revoked_context_denied(schema, role, 3, 'after restore', db=RESTORED)
            ensure(self.sql(role, self.scoped_read(schema, 'A', 'alice', 3), db=RESTORED) == 'fresh G3 fixture',
                   f'{schema} restored fresh G3 positive control')
            ensure(self.sql(role, self.scoped_read(schema, 'B', 'bob', 1), db=RESTORED) == 'B fixture',
                   f'{schema} restored B positive control')
        ensure(self.snapshot(RESTORED) == expected, 'restored denial checks leave fixture state unchanged')


def qualify_isolated(bin_dir, share):
    os.umask(0o077)
    directory = Path(tempfile.mkdtemp(prefix='soulsteads-pg-contract-'))
    fixture = None
    try:
        fixture = Fixture(bin_dir, share, directory)
        fixture.start()
        fixture.bootstrap()
        fixture.qualify()
        fixture.reenroll()
        fixture.restart()
        fixture.restore()
    finally:
        # A constructor failure launches nothing. Once startup is attempted,
        # keep the private directory unless shutdown has been confirmed.
        if fixture is not None:
            fixture.stop()
        shutil.rmtree(directory)
    print('PASS: disposable PostgreSQL authority contract fixture and confirmed teardown', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bin-dir', required=True, type=Path, help='trusted PostgreSQL binary directory')
    parser.add_argument('--share-dir', type=Path, help='optional matching trusted PostgreSQL share directory')
    parser.add_argument('--confirm-disposable-fixture', action='store_true', required=True)
    args = parser.parse_args()
    if os.geteuid() == 0:
        parser.error('run as an ordinary user, never root')
    bin_dir = args.bin_dir.resolve(strict=True)
    share = args.share_dir.resolve(strict=True) if args.share_dir else None
    if any(not (bin_dir / tool).is_file() or not os.access(bin_dir / tool, os.X_OK) for tool in TOOLS):
        parser.error('required PostgreSQL executables unavailable')
    bwrap = shutil.which('bwrap')
    if not bwrap:
        parser.error('blocked: Bubblewrap (bwrap) is required for a private network namespace')
    # No direct execution fallback or public child-mode flag. A failed
    # namespace launch cannot allocate a cluster or send a connection.
    child = ('import runpy, sys; from pathlib import Path; '
             'runpy.run_path(sys.argv[1])["qualify_isolated"]('
             'Path(sys.argv[2]), Path(sys.argv[3]) if sys.argv[3] else None)')
    result = subprocess.run([bwrap, '--unshare-net', '--unshare-pid', '--die-with-parent',
                             '--new-session', '--bind', '/', '/', '--proc', '/proc', '--dev', '/dev', '--',
                             sys.executable, '-IB', '-c', child, str(Path(__file__).resolve()),
                             str(bin_dir), str(share) if share else ''], check=False)
    if result.returncode:
        parser.exit(result.returncode if result.returncode > 0 else 128 - result.returncode,
                    'Fixture did not complete; there is no non-isolated fallback.\n')


if __name__ == '__main__':
    main()
