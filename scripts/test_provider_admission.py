"""Prove that an unfinished provider POST counts before its response."""
import http.client
from contextlib import closing
import threading
import unittest

import personal_vertical_fixture as fixture


class ProviderAdmissionTest(unittest.TestCase):
    def test_unfinished_post_is_counted_before_teardown(self):
        self.assertTrue(hasattr(fixture, 'ProviderHandler'), 'provider does not count admission')
        admitted = threading.Event()
        release = threading.Event()
        finished = threading.Event()

        class Handler(fixture.ProviderHandler):
            def handle_provider_post(self):
                admitted.set()
                if release.wait(3):
                    self.send_response(204)
                    self.end_headers()
                finished.set()

        with fixture.ProviderServer(('127.0.0.1', 0), Handler) as server:
            thread = threading.Thread(target=server.serve_forever)
            thread.start()
            try:
                with closing(http.client.HTTPConnection('127.0.0.1', server.server_port, timeout=3)) as client:
                    client.request('POST', '/v1/chat/completions')
                    self.assertTrue(admitted.wait(3))
                    self.assertFalse(finished.is_set())
                    self.assertEqual(server.request_count, 1)
                    release.set()
                    self.assertEqual(client.getresponse().status, 204)
            finally:
                release.set()
                server.shutdown()
                thread.join(3)
        self.assertTrue(finished.is_set())
        self.assertEqual(server.request_count, 1)
