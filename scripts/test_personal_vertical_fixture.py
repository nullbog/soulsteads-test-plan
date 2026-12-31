"""Offline regressions for qualification evidence and owned fixture cleanup."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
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


class FixtureSupervisor(unittest.TestCase):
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
