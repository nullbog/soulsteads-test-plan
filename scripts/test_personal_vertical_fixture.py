"""Offline regressions for qualification evidence and owned fixture cleanup."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import textwrap
from threading import Event
from types import SimpleNamespace
import unittest

from personal_vertical_fixture import cleanup_fixture, goal_matches
from run_personal_vertical_release import run_fixture


class GoalEvidence(unittest.TestCase):
    # The v0.2.0 and v0.3.0 goal-status --format json envelopes are identical.
    waiting = dict(type='durable_goal_status', version=1, session_id='selected',
                   disposition='waiting', disposition_reason='independent_review',
                   reason='goal_awaiting_review: selected Workboard epic needs independent review or closure')
    verified = dict(waiting, disposition='verified', disposition_reason='verified',
                    reason='goal_verified')

    def test_exact_wait_for_independent_review(self):
        self.assertTrue(goal_matches(self.waiting, 'selected', 'waiting', 'independent_review'))
        for overrides in (
            {'disposition': 'runnable'}, {'disposition': 'not_waiting'},
            {'disposition_reason': 'not_independent_review'}, {'disposition_reason': None},
            {'session_id': 'other'},
        ):
            with self.subTest(overrides=overrides):
                self.assertFalse(goal_matches(dict(self.waiting, **overrides),
                                              'selected', 'waiting', 'independent_review'))

    def test_exact_verified_disposition_and_session(self):
        self.assertTrue(goal_matches(self.verified, 'selected', 'verified'))
        for overrides in (
            {'disposition': 'cancelled'}, {'disposition': 'unverified'},
            {'disposition': None}, {'session_id': 'other'},
            {'type': 'unknown'}, {'version': True}, {'version': 2},
        ):
            with self.subTest(overrides=overrides):
                self.assertFalse(goal_matches(dict(self.verified, **overrides), 'selected', 'verified'))
        self.assertFalse(goal_matches([self.verified], 'selected', 'verified'))


class FixtureCleanup(unittest.TestCase):
    def test_attempts_every_action_after_independent_failures(self):
        calls = []
        closed, aborted = Event(), Event()

        def action(label, fail=False):
            def attempt():
                self.assertTrue(closed.is_set())
                self.assertTrue(aborted.is_set())
                calls.append(label)
                if fail:
                    raise OSError('never report raw cleanup details')
            return attempt

        failures = cleanup_fixture(
            closed, aborted, SimpleNamespace(close=action('browser', True)),
            [action('service1'), action('service2', True)], lambda stop: stop(),
            action('provider shutdown', True), action('provider close'),
            [SimpleNamespace(close=action('log', True))], action('fixture directory'),
        )
        self.assertEqual(calls, ['browser', 'service2', 'service1', 'provider shutdown',
                                 'provider close', 'log', 'fixture directory'])
        self.assertEqual(failures, ['browser', 'service', 'provider shutdown', 'log'])

    def test_cleanup_does_not_mark_admitted_client_aborted(self):
        closed, aborted = Event(), Event()
        closed.set()
        self.assertEqual(cleanup_fixture(closed, aborted, None, [], None, None, None, [], lambda: None), [])
        self.assertFalse(aborted.is_set())


class RestartEvidence(unittest.TestCase):
    def test_idle_restart_rechecks_original_journal_and_artifact(self):
        # The qualifier is a CLI with side effects at import. Execute its actual
        # evidence block with synthetic restart/readback and real disposable files.
        qualifier = Path(__file__).with_name('qualify_personal_vertical.py')
        block = qualifier.read_text().split('\n    assert not errors,errors\n', 1)[1].split('    # Output only fixture IDs', 1)[0]
        evidence = compile(textwrap.dedent(block), str(qualifier), 'exec')
        row = b'{"kind":"tool_attempt","name":"write_file"}\n'
        for change, reason in ((None, None), ('writes', 'write count changed'),
                               ('journal', 'journal changed'), ('extra', 'journal identity changed'),
                               ('provider', 'provider request failed'),
                               ('artifact', 'artifact changed')):
            with self.subTest(change=change), tempfile.TemporaryDirectory() as tmp:
                journal, artifact = Path(tmp) / 'original.jsonl', Path(tmp) / 'report.txt'
                journal.write_bytes(row)
                artifact.write_bytes(b'expected')
                errors = []
                def restart(*_args):
                    if change == 'writes':
                        journal.write_bytes(row * 2)
                    elif change == 'journal':
                        journal.write_bytes(row + b'{"kind":"extra"}\n')
                    elif change == 'extra':
                        journal.with_name('extra.jsonl').write_bytes(row)
                    elif change == 'artifact':
                        artifact.write_bytes(b'changed')
                    elif change == 'provider':
                        errors.append('extra request')
                turn = {'id': 'turn', 'state': 'completed'}
                snapshot = dict(id='conversation', turns=[turn])
                state = dict(json=json, journal=journal, artifact=artifact, expected=b'expected',
                             provider_steps=['write', 'discover', 'submit', 'final'], eager=False, errors=errors,
                             session_path=lambda: journal if list(journal.parent.glob('*.jsonl')) == [journal] else None,
                             request=lambda _port, _method, _path, **kw: (200 if 'headers' in kw or _path == '/login' else 401,
                                                                           {}, json.dumps(snapshot)),
                             saved=dict(snapshot, goalStatus='verified'), saved_turn=turn,
                             intentional_stops=set(), mp=None, stop=lambda _p: None,
                             start=restart, msg=None, msgport=None, manifest=None, extra={},
                             wait_for=lambda probe, _label: self.assertTrue(probe()), login=dict)
                if reason:
                    with self.assertRaisesRegex(AssertionError, reason):
                        exec(evidence, state)
                else:
                    exec(evidence, state)
                    self.assertEqual(state['writes'], 1)


class FixtureSupervisor(unittest.TestCase):
    def synthetic_wrapper(self, root, program, setup=''):
        qualifier = root / 'qualify_personal_vertical.py'
        qualifier.write_text(program)
        bootstrap = f"""
import functools, pathlib, sys, tempfile
sys.path.insert(0, {str(Path(__file__).resolve().parent)!r})
import run_personal_vertical_release as wrapper
wrapper.__file__ = {str(root / 'wrapper.py')!r}
wrapper.materialize = lambda *args: 'unused'
{setup}
wrapper.main()
"""
        return [sys.executable, '-B', '-c', bootstrap, '--messaging-version', '0.7.0']

    def test_success_is_published_after_reap_and_staging_cleanup(self):
        setup = """
reap = wrapper.reap_fixture_children
def record_reap():
    reap()
    print('reaped', flush=True)
wrapper.reap_fixture_children = record_reap
class Staging(tempfile.TemporaryDirectory):
    def __exit__(self, *args):
        super().__exit__(*args)
        assert not pathlib.Path(self.name).exists()
        print('stage removed', flush=True)
wrapper.tempfile.TemporaryDirectory = Staging
"""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            program = f"""
import pathlib, sys
for product in ('messaging', 'harness', 'workboard'):
    assert pathlib.Path(sys.argv[sys.argv.index('--' + product) + 1]) == pathlib.Path({tmp!r}) / ('soulsteads-' + product)
print('success')
"""
            command = self.synthetic_wrapper(root, program, setup) + ['--executables-dir', root]
            result = subprocess.run(command, capture_output=True, text=True, timeout=10)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.splitlines()[1:], ['reaped', 'stage removed', 'success'])

    def test_cleanup_failures_suppress_success_and_raw_diagnostics(self):
        for target in ('reaper', 'staging'):
            with self.subTest(target=target), tempfile.TemporaryDirectory() as tmp:
                setup = """
def fail():
    raise RuntimeError('private cleanup detail')
""" + ("wrapper.reap_fixture_children = fail" if target == 'reaper' else """
class Staging(tempfile.TemporaryDirectory):
    def __exit__(self, *args):
        super().__exit__(*args)
        fail()
wrapper.tempfile.TemporaryDirectory = Staging
""")
                program = "import json; print(json.dumps({'result': 'EXPECTED_REFUSAL'}))"
                result = subprocess.run(self.synthetic_wrapper(Path(tmp), program, setup),
                                        capture_output=True, text=True, timeout=10)
                self.assertEqual(result.returncode, 1)
                self.assertEqual(result.stderr, '')
                records = [json.loads(line) for line in result.stdout.splitlines()]
                self.assertEqual(len(records), 2, records)
                self.assertEqual(records[0]['lane'], '0.7.0')
                self.assertNotIn('result', records[0])
                self.assertEqual(records[1], {'result': 'FAIL', 'reason': 'qualification failed'})

    def test_sigterm_stops_and_reaps_independently_sessioned_descendant(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            marker = root / 'pids'
            worker = ('import os, pathlib, signal, time; '
                      'signal.signal(signal.SIGTERM, signal.SIG_IGN); '
                      f'pathlib.Path({str(marker)!r}).write_text(f"{{os.getpid()}} {{os.getsid(0)}}"); '
                      'time.sleep(30)')
            command = self.synthetic_wrapper(root, f"""
import subprocess, sys, time
subprocess.Popen([sys.executable, '-c', {worker!r}], start_new_session=True)
time.sleep(30)
""", 'wrapper.run_fixture = functools.partial(wrapper.run_fixture, grace=0.1)')
            # The outer test supervisor rescues orphans on RED rather than leaving
            # synthetic workers for PID 1. Check PIDs before that cleanup runs.
            witness = root / 'witness'
            driver = f"""
import pathlib, signal, subprocess, time
child = subprocess.Popen({command!r}, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
marker = pathlib.Path({str(marker)!r})
deadline = time.monotonic() + 4
while time.monotonic() < deadline:
    if marker.exists() and marker.stat().st_size:
        break
    time.sleep(0.01)
pid, sid = map(int, marker.read_text().split())
child.send_signal(signal.SIGTERM)
assert child.wait(timeout=4) is not None
pathlib.Path({str(witness)!r}).write_text(f'{{child.returncode}} {{pid == sid}} {{pathlib.Path(f"/proc/{{pid}}").exists()}}')
"""
            self.assertEqual(run_fixture([sys.executable, '-c', driver], os.environ, timeout=10), 0)
            self.assertEqual(witness.read_text(), '143 True False')

    def test_local_executables_go_to_supervised_qualifier_pin_check(self):
        wrapper = Path(__file__).with_name('run_personal_vertical_release.py')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            marker = root / 'executed'
            for name in ('soulsteads-messaging', 'soulsteads-harness', 'soulsteads-workboard'):
                binary = root / name
                binary.write_text(f'#!/bin/sh\ntouch "{marker}"\n')
                binary.chmod(0o700)
            result = subprocess.run([sys.executable, '-B', wrapper, '--messaging-version', '0.7.0',
                                     '--executables-dir', root], capture_output=True, text=True, timeout=10)
            self.assertEqual(result.returncode, 1, result.stderr)
            self.assertEqual(json.loads(result.stdout.splitlines()[-1]),
                             {'result': 'FAIL', 'reason': 'qualification failed'})
            self.assertEqual(result.stderr, '')
            self.assertFalse(marker.exists())

    def test_timeout_reaps_children_in_independent_sessions(self):
        with tempfile.TemporaryDirectory() as tmp:
            marker = Path(tmp) / 'pids'
            # Each worker starts independently of its parent group and ignores TERM.
            program = """
import os, signal, subprocess, sys, time
marker = sys.argv[1]
signal.signal(signal.SIGTERM, signal.SIG_IGN)
with open(marker, 'a') as report:
    report.write(f'{os.getpid()} {os.getsid(0)}\\n')
if int(sys.argv[2]):
    subprocess.Popen([sys.executable, '-c', sys.argv[3], marker, str(int(sys.argv[2])-1), sys.argv[3]],
                     start_new_session=True)
time.sleep(60)
"""
            with self.assertRaises(subprocess.TimeoutExpired):
                run_fixture([sys.executable, '-c', program, str(marker), '2', program],
                            env=os.environ, timeout=2, grace=0.1)
            identities = [tuple(map(int, row.split())) for row in marker.read_text().splitlines()]
            self.assertEqual(len(identities), 3)
            self.assertNotEqual(identities[0][1], identities[1][1])
            self.assertNotEqual(identities[1][1], identities[2][1])
            for pid, _ in identities:
                self.assertFalse(Path(f'/proc/{pid}').exists(), f'owned PID {pid} remains')

    def test_normal_exit_status_preserved(self):
        self.assertEqual(run_fixture([sys.executable, '-c', 'raise SystemExit(78)'],
                                     env=os.environ, timeout=2), 78)


if __name__ == '__main__':
    unittest.main()
