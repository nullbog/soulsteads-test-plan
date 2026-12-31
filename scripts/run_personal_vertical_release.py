#!/usr/bin/env python3
"""Download pinned public release archives and run one isolated Linux API fixture.
No credentials, installers, release mutations, or real providers are used.
"""
import argparse
import ctypes
import hashlib
import json
import os
import pathlib
import shutil
import signal
import platform
import subprocess
import sys
import tarfile
import tempfile
import time

PR_SET_CHILD_SUBREAPER = 36

PINS = {
    "0.7.0": (
        "soulsteads-agent-messaging", "v0.7.0",
        "soulsteads-agent-messaging-v0.7.0-linux-x86_64.tar.gz",
        "85d7d36e028c4c0adb7264f2b210d123e1b166d8c2a343c403fd98c99dc39ac5",
        "700fc449de731091f72675c21985e68a0847ce11c74e040301b8b49a72d42275",
        "soulsteads-agent-messaging-linux-x86_64/soulsteads-messaging",
        "836c390c231a69642251e48c38a0fd96c2d7fda26cc0041826188bd490112b77",
    ),
    "0.8.0": (
        "soulsteads-agent-messaging", "v0.8.0",
        "soulsteads-agent-messaging-v0.8.0-linux-x86_64.tar.gz",
        "7acbb7402e566b69bebf3ffc049e679e633e68f87aa6630c3c89260abbb50435",
        "c72ed1a414ff7a84680cff6cb3b99ea70f74348869a232cb0a42c40ddfa453ef",
        "soulsteads-agent-messaging-linux-x86_64/soulsteads-messaging",
        "39acc56eb20b21c18c7c0d91dd96f57ad8de749c43da859a3fbc620a670ed4cb",
    ),
    "harness": (
        "soulsteads-agent-harness", "v0.3.0",
        "soulsteads-harness-0.3.0-linux-amd64.tar.gz",
        "21bd7c2eb7ce6bf43597ca88a44f752d37279ebf5ce0a15ee5288dabf5e3bcb0",
        "aea0deb4513416cb966df64493e5c967e255cf2659fbc7a93290f01877214e6c",
        "soulsteads-harness",
        "419a1f08191338127a0d2378936a28b479066b819a70f3f77d710629ce777662",
    ),
    "harness_catalog": (
        "soulsteads-agent-harness", "v0.2.0",
        "soulsteads-harness-0.2.0-linux-amd64.tar.gz",
        "406aa3381a31f3c9ffc80308267a378100a8a89e4d7bbcba56eda376588e118d",
        "7e5fc14a871b8119b8a6269049757813a1dd38e39c17e2439dea3700b6bb7e91",
        "soulsteads-harness",
        "1b6f9b9d006550527e1b72c2191c52512147366bc0c0defc2e10dcf3be57da98",
    ),
    "workboard": (
        "soulsteads-agent-workboard", "v0.5.0",
        "soulsteads-agent-workboard-linux-x86_64.tar.gz",
        "b97d6723e884d2502ededbf390756a6fbee17bc4b07c11afe2fb4bcd5712025a",
        "24df7ab7f52292b6a3bcff2b7483242bde33898a4f176368b05e63d3fe688a01",
        "soulsteads-agent-workboard-linux-x86_64/soulsteads-workboard",
        "04562b72dd2755319f608330780ed2bd16c73de6750a39b007598149c22795b3",
    ),
}

def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def download(url, output, expected, env):
    # No ~/.curlrc, credentials, plaintext HTTP redirects, arbitrary URLs or provider requests.
    subprocess.run(["curl", "-q", "--fail", "--silent", "--show-error", "--location",
                    "--proto", "=https", "--proto-redir", "=https",
                    "--max-time", "180", "--output", str(output), url],
                   env=env, check=True, timeout=190)
    if sha(output) != expected:
        raise ValueError("downloaded bytes do not match release pin")

def materialize(root, key, name, env):
    repo, tag, filename, sums_sha, archive_sha, member_name, binary_sha = PINS[key]
    folder = root / name
    folder.mkdir(mode=0o700)
    base = f"https://github.com/soulsteads/{repo}/releases/download/{tag}/"
    sums = folder / "SHA256SUMS"
    archive = folder / filename
    download(base + "SHA256SUMS", sums, sums_sha, env)
    matches = [line.split()[0] for line in sums.read_text().splitlines()
               if len(line.split()) == 2 and line.split()[1].lstrip("*") == filename]
    if matches != [archive_sha]:
        raise ValueError("pinned published SHA256SUMS does not identify exact archive")
    download(base + filename, archive, archive_sha, env)
    binary = folder / pathlib.PurePosixPath(member_name).name
    with tarfile.open(archive, "r:gz") as source:
        members = [m for m in source.getmembers() if m.name == member_name]
        if len(members) != 1 or not members[0].isreg():
            raise ValueError("archive does not contain exactly one regular executable")
        with source.extractfile(members[0]) as stream, binary.open("xb") as output:
            while chunk := stream.read(1024 * 1024):
                output.write(chunk)
    if sha(binary) != binary_sha:
        raise ValueError("executable SHA-256 does not match release pin")
    binary.chmod(0o700)
    print(json.dumps({"verified_archive": filename, "archive_sha256": archive_sha,
                      "binary_sha256": binary_sha, "sha256sums_sha256": sums_sha}), flush=True)
    return binary

def reap_fixture_children():
    # Messaging's ACP child and Harness's stdio MCP child use independent
    # groups. Subreaper adoption finds descendants regardless of group/session,
    # without signalling anything outside this wrapper's child tree.
    deadline = time.monotonic() + 10
    children = pathlib.Path('/proc/thread-self/children')
    while True:
        try:
            pid, _ = os.waitpid(-1, os.WNOHANG)
        except ChildProcessError:
            return
        if pid:
            continue
        for child in children.read_text().split():
            # A listed direct child retains its PID until this thread reaps it.
            try:
                os.kill(int(child), signal.SIGKILL)
            except ProcessLookupError:
                pass
        if time.monotonic() >= deadline:
            raise RuntimeError('could not reap all owned fixture processes')
        time.sleep(0.025)


def run_fixture(command, env, timeout=360, grace=10):
    # The single-threaded wrapper must exclusively own its children here.
    try:
        os.waitid(os.P_ALL, 0, os.WEXITED | os.WNOHANG | os.WNOWAIT)
    except ChildProcessError:
        pass
    else:
        raise RuntimeError('fixture supervisor already has children')
    libc = ctypes.CDLL(None, use_errno=True)
    if libc.prctl(PR_SET_CHILD_SUBREAPER, 1, 0, 0, 0) != 0:
        code = ctypes.get_errno()
        raise OSError(code, os.strerror(code))
    # Fail before launching if procfs cannot enumerate adopted children.
    pathlib.Path('/proc/thread-self/children').read_text()
    process = None
    try:
        process = subprocess.Popen(command, env=env, start_new_session=True)
        try:
            return process.wait(timeout=timeout)
        except (subprocess.TimeoutExpired, KeyboardInterrupt):
            process.terminate()
            try:
                process.wait(timeout=grace)
            except subprocess.TimeoutExpired:
                pass
            raise
    finally:
        try:
            if process is not None and process.poll() is None:
                process.kill()
                process.wait(timeout=5)
        finally:
            reap_fixture_children()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--messaging-version", choices=("0.7.0", "0.8.0"), required=True)
    parser.add_argument('--harness-version', choices=('0.3.0','0.2.0'), default='0.3.0')
    parser.add_argument('--client', choices=('http','browser'), default='http')
    args = parser.parse_args()
    if args.harness_version == '0.2.0' and (args.messaging_version != '0.7.0' or args.client != 'http'):
        parser.error('Harness v0.2.0 is admitted only in the distinct Messaging v0.7.0 Manager-catalog HTTP control')
    if sys.version_info < (3, 11) or platform.system() != "Linux" or platform.machine() != "x86_64":
        raise SystemExit("Requires Linux x86_64 and Python 3.11+")
    print(json.dumps({"runner": platform.platform(), "libc": platform.libc_ver(),
                      "python": platform.python_version(), "lane": args.messaging_version,
                      "harness_version": args.harness_version,
                      "client": args.client}), flush=True)
    with tempfile.TemporaryDirectory(prefix="soulsteads-release-pins-") as directory:
        root = pathlib.Path(directory)
        root.chmod(0o700)
        home = root / "home"
        home.mkdir(mode=0o700)
        env = {"PATH": "/usr/bin:/bin", "HOME": str(home), "LANG": "C.UTF-8",
               "TMPDIR": str(root)}
        msg = materialize(root, args.messaging_version, "messaging", env)
        har = materialize(root, "harness_catalog" if args.harness_version == "0.2.0" else "harness", "harness", env)
        wb = materialize(root, "workboard", "workboard", env)
        command = [sys.executable, str(pathlib.Path(__file__).with_name("qualify_personal_vertical.py")),
                   "--messaging-version", args.messaging_version, "--harness-version", args.harness_version,
                   "--client", args.client,
                   "--messaging", str(msg), "--harness", str(har), "--workboard", str(wb)]
        if args.client == 'browser':
            chrome = shutil.which('google-chrome') or shutil.which('chromium')
            driver = shutil.which('chromedriver')
            if not (chrome and driver):
                print(json.dumps({'result':'BLOCKED','reason':'preinstalled Chrome or ChromeDriver is absent'}))
                raise SystemExit(78)
            command += ['--chrome', chrome, '--chromedriver', driver]
        try:
            status = run_fixture(command, env)
        except subprocess.TimeoutExpired:
            print(json.dumps({'result': 'FAIL', 'reason': 'qualification timed out'}))
            raise SystemExit(124)
        raise SystemExit(status)

if __name__ == "__main__":
    main()
