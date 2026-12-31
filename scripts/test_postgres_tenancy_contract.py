"""Offline regressions for the disposable PostgreSQL qualification harness."""
import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import call, patch


spec = importlib.util.spec_from_file_location(
    'postgres_fixture', Path(__file__).with_name('qualify-postgres-tenancy-contract.py'))
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)


def cli_args(root):
    return [str(Path(fixture.__file__)), '--bin-dir', str(root),
            '--confirm-disposable-fixture']


class IsolationTests(unittest.TestCase):
    def test_public_cli_never_constructs_fixture_if_namespace_launch_fails(self):
        with tempfile.TemporaryDirectory() as tmp, \
             patch.object(sys, 'argv', cli_args(tmp)), \
             patch.object(fixture.os, 'geteuid', return_value=1000), \
             patch.object(fixture.os, 'access', return_value=True), \
             patch.object(Path, 'is_file', return_value=True), \
             patch.object(fixture.shutil, 'which', return_value='/usr/bin/bwrap'), \
             patch.object(fixture.tempfile, 'mkdtemp', side_effect=AssertionError('allocated outside private namespace')) as allocate, \
             patch.object(fixture, 'Fixture') as construct, \
             patch.object(fixture.subprocess, 'run', return_value=subprocess.CompletedProcess([], 1)) as run:
            with self.assertRaises(SystemExit) as err:
                fixture.main()
        self.assertEqual(err.exception.code, 1)
        allocate.assert_not_called()
        construct.assert_not_called()
        run.assert_called_once()
        self.assertIn('--unshare-net', run.call_args.args[0])
        self.assertIn('--unshare-pid', run.call_args.args[0])
        self.assertIn('--dev', run.call_args.args[0])
        self.assertEqual(run.call_args.args[0][0], '/usr/bin/bwrap')

    def test_port_bind_failure_removes_new_private_directory(self):
        with tempfile.TemporaryDirectory() as tmp, \
             patch.object(fixture.tempfile, 'tempdir', tmp), \
             patch.object(fixture.os, 'umask'), \
             patch.object(fixture, 'local_port', side_effect=OSError('mocked bind failure')), \
             patch.object(fixture.subprocess, 'run') as run:
            with self.assertRaisesRegex(OSError, 'mocked bind failure'):
                fixture.qualify_isolated(Path(tmp), None)
            self.assertEqual(list(Path(tmp).iterdir()), [])
        run.assert_not_called()


class AuthorityTests(unittest.TestCase):
    def setUp(self):
        with patch.object(fixture, 'local_port', return_value=5432):
            self.cluster = fixture.Fixture(Path('/unused'), None, Path('/unused'))
        for method in ('sql', 'snapshot', 'run', 'denied', 'start_server', 'stop'):
            mocked = patch.object(self.cluster, method)
            self.addCleanup(mocked.stop)
            setattr(self, method, mocked.start())
        self.sql.side_effect = self.result_for_query
        self.snapshot.return_value = ('fixture state',)

    @staticmethod
    def result_for_query(role, query, db=fixture.DATABASE):
        if query.startswith('SELECT i.content'):
            if "m.principal='bob'" in query:
                return 'B fixture'
            if 'm.generation=3' in query:
                return 'fresh G3 fixture'
        return ''

    def qualify_with_membership_update_result(self, update_result):
        revoked = set()
        schemas = {role: schema for schema, role in fixture.PRODUCTS.items()}

        def initial_controls(role, query, db=fixture.DATABASE):
            if 'SET active=false,generation=2' in query:
                revoked.add(query.split()[1].split('.')[0])
                return update_result
            if query.startswith('UPDATE') and "content='winner 1'" in query:
                return '2'
            if (query.startswith('SELECT i.content') and "i.workspace='A'" in query
                    and 'm.generation=1' in query and schemas[role] not in revoked):
                return 'A fixture'
            return self.result_for_query(role, query, db)

        self.sql.side_effect = initial_controls
        self.cluster.qualify()

    def test_revocation_fails_if_membership_transition_is_not_confirmed(self):
        with self.assertRaisesRegex(RuntimeError, 'revocation establishes inactive G2'):
            self.qualify_with_membership_update_result('')

    def test_revocation_checks_inactive_membership_at_its_matching_generation(self):
        self.qualify_with_membership_update_result('2|f')
        for schema, role in fixture.PRODUCTS.items():
            queries = [args[1] for args, _ in self.sql.call_args_list]
            after_revocation = next(i for i, query in enumerate(queries)
                                    if query.startswith(f'UPDATE {schema}.membership SET active=false'))
            queries = [args[1] for args, _ in self.sql.call_args_list[after_revocation + 1:]
                       if args[0] == role]
            with self.subTest(schema=schema, operation='read'):
                self.assertIn(self.cluster.scoped_read(schema, 'A', 'alice', 2), queries)
            with self.subTest(schema=schema, operation='write'):
                self.assertTrue(any(query.startswith(f'UPDATE {schema}.item') and "i.workspace='A'" in query
                                    and 'i.revision=2' in query and 'm.generation=2' in query
                                    for query in queries), 'missing inactive G2 write at matching revision')

    def assert_stale_writes_exercised(self, db):
        for schema, role in fixture.PRODUCTS.items():
            queries = [args[1] for args, kwargs in self.sql.call_args_list
                       if args[0] == role and kwargs.get('db', fixture.DATABASE) == db]
            for generation in (1, 2):
                with self.subTest(schema=schema, db=db, generation=generation):
                    self.assertTrue(any(query.startswith(f'UPDATE {schema}.item') and "i.workspace='A'" in query
                                        and 'i.revision=3' in query and f'm.generation={generation}' in query
                                        for query in queries), 'missing stale write at matching revision')

    def test_restart_retries_stale_writes(self):
        self.cluster.restart()
        self.assert_stale_writes_exercised(fixture.DATABASE)

    def test_restore_retries_stale_writes(self):
        self.cluster.restore()
        self.assert_stale_writes_exercised(fixture.RESTORED)

    def test_restore_checks_cross_schema_write_permission(self):
        self.cluster.restore()
        for schema, role in fixture.PRODUCTS.items():
            other = next(s for s in fixture.PRODUCTS if s != schema)
            self.assertTrue(any(args[0] == role and args[1].startswith(f'UPDATE {other}.item ')
                                and kwargs.get('db') == fixture.RESTORED
                                for args, kwargs in self.denied.call_args_list))

    def test_restart_fails_if_denial_checks_change_state(self):
        self.snapshot.side_effect = [('original',), ('original',), ('changed',)]
        with self.assertRaisesRegex(RuntimeError, 'restart.*denial.*unchanged'):
            self.cluster.restart()
        self.assertEqual(self.snapshot.call_args_list, [call(fixture.DATABASE)] * 3)

    def test_restore_fails_if_denial_checks_change_state(self):
        self.snapshot.side_effect = [('original',), ('original',), ('changed',)]
        with self.assertRaisesRegex(RuntimeError, 'restored.*denial.*unchanged'):
            self.cluster.restore()
        self.assertEqual(self.snapshot.call_args_list, [call(fixture.DATABASE), call(fixture.RESTORED), call(fixture.RESTORED)])
