"""Goal-status evidence and teardown for the personal vertical fixture."""

import http.server
import threading


class ProviderServer(http.server.ThreadingHTTPServer):
    # server_close joins all request threads before evidence can be published.
    daemon_threads = False

    def __init__(self, address, handler):
        self._lock = threading.Lock()
        self._request_count = 0
        super().__init__(address, handler)

    def record_admission(self):
        with self._lock:
            self._request_count += 1

    @property
    def request_count(self):
        with self._lock:
            return self._request_count


class ProviderHandler(http.server.BaseHTTPRequestHandler):
    timeout = 5

    def log_message(self, *_):
        pass

    def do_POST(self):
        self.server.record_admission()
        self.handle_provider_post()


def goal_matches(snapshot, session, disposition, disposition_reason=None):
    # Harness v0.2.0/v0.3.0 `goal-status --format json` (src/main.rs and
    # src/journal/goals.rs) uses the top-level disposition and a typed reason.
    return (isinstance(snapshot, dict)
            and snapshot.get('type') == 'durable_goal_status'
            and type(snapshot.get('version')) is int and snapshot['version'] == 1
            and snapshot.get('session_id') == session
            and snapshot.get('disposition') == disposition
            and (disposition_reason is None
                 or snapshot.get('disposition_reason') == disposition_reason))


def cleanup_fixture(client_closed, fixture_aborted, browser, procs, stop,
                    shutdown_provider, close_provider, logs, remove_fixture):
    if not client_closed.is_set():
        fixture_aborted.set()
    client_closed.set()
    failures = []

    def attempt(label, action, *args):
        try:
            action(*args)
        except Exception:
            # Report the failed stage, not exception text that may contain fixture inputs.
            failures.append(label)

    if browser is not None:
        attempt('browser', browser.close)
    for process in reversed(procs):
        attempt('service', stop, process)
    if shutdown_provider is not None:
        attempt('provider shutdown', shutdown_provider)
    if close_provider is not None:
        attempt('provider close', close_provider)
    for log in logs:
        attempt('log', log.close)
    attempt('fixture directory', remove_fixture)
    return failures
