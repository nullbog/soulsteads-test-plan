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
import stat
import platform
import subprocess
import sys
import tarfile
import tempfile
import time

PR_SET_CHILD_SUBREAPER = 36

PINS = {
    # Linux artifact pins. Accepting a reviewed checksum list does not qualify newly listed assets.
    "new_messaging": (
        "soulsteads-agent-messaging", "v0.9.0",
        "soulsteads-agent-messaging-v0.9.0-linux-x86_64.tar.gz",
        "58ed6668c4432ede44462e527ecc854e823b6fc607985a32320ae16bd2f9f864",
        "af454f067ee6dc6fec596051bb3129aca8e4c3052eaeae5c3801417a1e72107c",
        "soulsteads-agent-messaging-linux-x86_64/soulsteads-messaging",
        "e832e4fe3905c57cb26abb1c34a6823b8d384730b8ff7fdcfeaa46e09eba6058",
    ),
    "new_harness": (
        "soulsteads-agent-harness", "v0.4.0",
        "soulsteads-harness-0.4.0-linux-amd64.tar.gz",
        "c579803381f60a145895a0c5a21be277967d4f7c8c70e4a53f81c173a32074af",
        "7364515353f278f14425a47d27c2b92c95e71b95b27eec505955ee2f9e655b75",
        "soulsteads-harness",
        "dbe89a3e41cf2662e98c33c41f8f53e67732fa884ab79a359a7bd5f0229b68a5",
    ),
    "new_workboard": (
        "soulsteads-agent-workboard", "v0.6.0",
        "soulsteads-agent-workboard-linux-x86_64.tar.gz",
        "b5ca3f9f8487669062c929d933a1afba04391a289fea71fb3358efb4d2564850",
        "802e76d7a4851a5f19561423d3a8ec3d5b2773b030ce387ecb99d9883563aa27",
        "soulsteads-agent-workboard-linux-x86_64/soulsteads-workboard",
        "1a42d6f9d261cc35b2b6d31c5d258827081daf031dc85be07f9b6a46ab0ef7d8",
    ),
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

# Removing the single added macOS checksum row reproduces the original published
# Harness manifest byte for byte. Linux archive and member pins are unchanged.
ADDITIONAL_MANIFEST_PINS = {
    "new_harness": ("61102690b8b20765b160c5a9f77c14a842b0e6a8e5a7930176fe4f4fa840d970",),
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
    if sha(output) not in expected:
        raise ValueError("downloaded bytes do not match release pin")

def copy_pinned(source, output, expected):
    # Explicit read-only pre-acquisition input; still verify the copied bytes.
    # Never follow a supplied symlink or open a stream/device as an archive.
    fd = os.open(source, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as stream:
        if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
            raise ValueError("pre-acquired input must be a regular file")
        with output.open("xb") as destination:
            shutil.copyfileobj(stream, destination, 1024 * 1024)
    if sha(output) not in expected:
        raise ValueError("pre-acquired bytes do not match release pin")


def materialize(root, key, name, env, archive_dir=None):
    repo, tag, filename, sums_sha, archive_sha, member_name, binary_sha = PINS[key]
    folder = root / name
    folder.mkdir(mode=0o700)
    base = f"https://github.com/soulsteads/{repo}/releases/download/{tag}/"
    sums = folder / "SHA256SUMS"
    archive = folder / filename
    manifest_pins = (sums_sha, *ADDITIONAL_MANIFEST_PINS.get(key, ()))
    source = archive_dir / name if archive_dir is not None else None
    if source is not None and (source.is_symlink() or not source.is_dir()):
        raise ValueError("pre-acquired product directory must be a real directory")
    if source is None:
        download(base + "SHA256SUMS", sums, manifest_pins, env)
    else:
        copy_pinned(source / "SHA256SUMS", sums, manifest_pins)
    matches = [line.split()[0] for line in sums.read_text().splitlines()
               if len(line.split()) == 2 and line.split()[1].lstrip("*") == filename]
    if matches != [archive_sha]:
        raise ValueError("pinned published SHA256SUMS does not identify exact archive")
    if source is None:
        download(base + filename, archive, (archive_sha,), env)
    else:
        copy_pinned(source / filename, archive, (archive_sha,))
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
                      "binary_sha256": binary_sha, "sha256sums_sha256": sha(sums)}), flush=True)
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


class FixtureCancelled(Exception):
    pass


def run_fixture(command, env, timeout=360, grace=10, *, stdout=None, cancelled=lambda: False):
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
    if cancelled():
        raise FixtureCancelled
    process = None
    try:
        process = subprocess.Popen(command, env=env, start_new_session=True,
                                   stdout=stdout, stderr=subprocess.DEVNULL)
        try:
            deadline = time.monotonic() + timeout
            while not cancelled():
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise subprocess.TimeoutExpired(command, timeout)
                try:
                    return process.wait(timeout=min(remaining, 0.1))
                except subprocess.TimeoutExpired:
                    continue
            raise FixtureCancelled
        except (subprocess.TimeoutExpired, KeyboardInterrupt, FixtureCancelled):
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
    parser.add_argument("--messaging-version", choices=("0.7.0", "0.8.0"))
    parser.add_argument('--harness-version', choices=('0.3.0','0.2.0'), default='0.3.0')
    parser.add_argument('--new-release-lane', choices=('eager-reviewed','deferred-refusal'))
    parser.add_argument('--archive-dir', type=pathlib.Path, help='Explicit pre-acquired files in messaging/harness/workboard subdirs; exact pinned bytes only')
    parser.add_argument('--executables-dir', type=pathlib.Path,
                        help='Trusted directory with the three preverified release executables; no download')
    parser.add_argument('--client', choices=('http','browser'), default='http')
    parser.add_argument('--chrome', type=pathlib.Path, help='Exact preinstalled Chrome executable for new eager-reviewed browser lane')
    args = parser.parse_args()
    if args.executables_dir is not None and args.archive_dir is not None:
        parser.error('--executables-dir cannot be combined with --archive-dir')
    if args.archive_dir is not None:
        if not args.new_release_lane or args.archive_dir.is_symlink() or not args.archive_dir.is_dir():
            parser.error('--archive-dir requires a new-release lane and a real directory')
        args.archive_dir = args.archive_dir.resolve(strict=True)
    if bool(args.new_release_lane) == bool(args.messaging_version):
        parser.error('Choose exactly one historical Messaging version or new-release lane')
    if args.new_release_lane and (args.harness_version != '0.3.0' or (args.new_release_lane == 'deferred-refusal' and args.client != 'http')):
        parser.error('New-release lanes use their own exact pins; deferred refusal uses HTTP only')
    if bool(args.chrome) != bool(args.new_release_lane == 'eager-reviewed' and args.client == 'browser'):
        parser.error('--chrome is required only for new eager-reviewed browser lane')
    if args.chrome is not None:
        args.chrome = args.chrome.resolve(strict=True)
    if args.harness_version == '0.2.0' and (args.messaging_version != '0.7.0' or args.client != 'http'):
        parser.error('Harness v0.2.0 is admitted only in the distinct Messaging v0.7.0 Manager-catalog HTTP control')
    if sys.version_info < (3, 11) or platform.system() != "Linux" or platform.machine() != "x86_64":
        raise SystemExit("Requires Linux x86_64 and Python 3.11+")
    print(json.dumps({"runner": platform.platform(), "libc": platform.libc_ver(),
                      "python": platform.python_version(), "lane": args.new_release_lane or args.messaging_version,
                      "harness_version": "0.4.0" if args.new_release_lane else args.harness_version,
                      "client": args.client,
                      "acquisition": ("preverified_executables" if args.executables_dir is not None else
                                      "preacquired_checksum_verified" if args.archive_dir is not None else
                                      "clean_https_download")}), flush=True)
    cancelled = False

    def cancel(_number, _frame):
        # Don't interrupt Popen before it records ownership or interrupt cleanup.
        nonlocal cancelled
        cancelled = True

    previous = signal.signal(signal.SIGTERM, cancel)
    try:
        reason = 'qualification failed'
        try:
            status, output = qualify(args, lambda: cancelled)
        except FixtureCancelled:
            status = 128 + signal.SIGTERM
        except KeyboardInterrupt:
            status, reason = 130, 'qualification interrupted'
        except subprocess.TimeoutExpired:
            status, reason = 124, 'qualification timed out'
        except (OSError, ValueError, RuntimeError, subprocess.SubprocessError, tarfile.TarError):
            status = 1
        if cancelled:
            status, reason = 128 + signal.SIGTERM, 'qualification cancelled'
        if status == 0:
            sys.stdout.write(output)
        elif status == 78:
            print(json.dumps({'result': 'BLOCKED', 'reason': 'qualification prerequisites unavailable'}))
        else:
            print(json.dumps({'result': 'FAIL', 'reason': reason}))
        raise SystemExit(status if status >= 0 else 128 - status)
    finally:
        signal.signal(signal.SIGTERM, previous)


def qualify(args, cancelled):
    with tempfile.TemporaryDirectory(prefix="soulsteads-release-pins-") as directory:
        root = pathlib.Path(directory)
        root.chmod(0o700)
        home = root / "home"
        home.mkdir(mode=0o700)
        env = {"PATH": "/usr/bin:/bin", "HOME": str(home), "LANG": "C.UTF-8",
               "TMPDIR": str(root), "PYTHONDONTWRITEBYTECODE": "1"}
        if args.executables_dir is None:
            msg = materialize(root, "new_messaging" if args.new_release_lane else args.messaging_version, "messaging", env, args.archive_dir)
            har = materialize(root, "new_harness" if args.new_release_lane else ("harness_catalog" if args.harness_version == "0.2.0" else "harness"), "harness", env, args.archive_dir)
            wb = materialize(root, "new_workboard" if args.new_release_lane else "workboard", "workboard", env, args.archive_dir)
        else:
            source = args.executables_dir.resolve(strict=True)
            msg, har, wb = (source / f'soulsteads-{p}' for p in ('messaging', 'harness', 'workboard'))
        command = [sys.executable, str(pathlib.Path(__file__).with_name("qualify_personal_vertical.py")),
                   "--client", args.client,
                   "--messaging", str(msg), "--harness", str(har), "--workboard", str(wb)]
        if args.new_release_lane:
            command += ['--new-release-lane', args.new_release_lane]
        else:
            command += ['--messaging-version', args.messaging_version, '--harness-version', args.harness_version]
        if args.client == 'browser' and args.new_release_lane:
            command += ['--chrome', str(args.chrome)]
        elif args.client == 'browser':
            chrome = shutil.which('google-chrome') or shutil.which('chromium')
            driver = shutil.which('chromedriver')
            if not (chrome and driver):
                return 78, ''
            command += ['--chrome', chrome, '--chromedriver', driver]
        # An inherited pipe can stay open in a detached descendant. Spool to a
        # file and read it only after the supervisor has reaped the whole tree.
        with tempfile.TemporaryFile(dir=root) as spool:
            status = run_fixture(command, env, stdout=spool, cancelled=cancelled)
            if status:
                return status, ''
            spool.seek(0)
            return status, spool.read().decode('utf-8')

if __name__ == "__main__":
    main()
