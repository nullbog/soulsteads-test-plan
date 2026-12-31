"""Manual integration regression: set PERSONAL_VERTICAL_RELEASE_BIN_DIR to the
three extracted, pinned Linux release executables. No downloads or external provider.
"""
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest
import uuid


@unittest.skipUnless(os.environ.get('PERSONAL_VERTICAL_RELEASE_BIN_DIR'),
                     'requires the three exact public release executables')
class DeferredRefusalTest(unittest.TestCase):
    def run_fixture(self, prelude=()):
        binaries = Path(os.environ['PERSONAL_VERTICAL_RELEASE_BIN_DIR']).resolve()
        script = Path(__file__).resolve().with_name('qualify_personal_vertical.py')
        return subprocess.run([
            sys.executable, *prelude, str(script), '--new-release-lane', 'deferred-refusal',
            '--messaging', str(binaries / 'soulsteads-messaging'),
            '--harness', str(binaries / 'soulsteads-harness'),
            '--workboard', str(binaries / 'soulsteads-workboard'),
        ], capture_output=True, text=True, timeout=90)

    def test_unsent_refusal_response_cannot_pass(self):
        # Delay and then fail only the synthetic provider's final response write.
        # The released binaries, real admissions and journal are unchanged.
        run = self.run_fixture(('-c', '''
from pathlib import Path
import runpy, socketserver, sys, threading
write = socketserver._SocketWriter.write

def fixture_write(self, data):
    if b'The documented deferred schema budget prevented' in data:
        threading.Event().wait(4)
        raise BrokenPipeError('controlled loopback fixture write failure')
    return write(self, data)

socketserver._SocketWriter.write = fixture_write
sys.argv = sys.argv[1:]
sys.path.insert(0, str(Path(sys.argv[0]).parent))
runpy.run_path(sys.argv[0], run_name='__main__')
'''))
        self.assertEqual(run.returncode, 1, run.stdout + run.stderr)
        result = json.loads(run.stdout)
        self.assertEqual(result['result'], 'FAIL')
        self.assertEqual(result['provider_steps_completed'], ['write_file', 'discover_board'])
        self.assertEqual(result['provider_assertion_failures'], 1)

    def test_expected_refusal_includes_settled_readback(self):
        run = self.run_fixture()
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        result = json.loads(run.stdout)
        self.assertEqual(result['result'], 'EXPECTED_REFUSAL')
        self.assertIn('messaging_turn_state', result)
        self.assertEqual(result['messaging_turn_state'], 'interrupted')
        self.assertEqual(str(uuid.UUID(result['turn_id'])), result['turn_id'])
        self.assertEqual(str(uuid.UUID(result['conversation_id'])), result['conversation_id'])
        self.assertEqual(result['harness_run_status'], 'blocked')
        self.assertEqual(result['workboard_project'], 'QA')
        self.assertEqual(result['workboard_issue'], 'QA-1')
        self.assertEqual(result['workboard_state'], 'in_progress')
        self.assertFalse(result['workboard_submission'])
        self.assertFalse(result['workboard_review'])
        self.assertFalse(result['reviewed_completion'])
        self.assertFalse(result['writer_attempted'])
        self.assertEqual(result['provider_request_count'], 3)
        self.assertEqual(result['tool_attempt_count'], 2)
        self.assertEqual(result['actual_file_writes'], 1)


if __name__ == '__main__':
    unittest.main()
