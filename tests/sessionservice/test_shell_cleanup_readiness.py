"""Credential cleanup survives teardown immediately after authenticated startup."""

import json
import os
import shutil
import subprocess
import time
from argparse import Namespace
from pathlib import Path

import pytest

from panopticon.core.models import LifecyclePhase
from panopticon.sessionservice import shell_liveness
from panopticon.sessionservice.local_runner import _subprocess_run
from panopticon.sessionservice.shell_runner import ShellRunner


def _runner(tmp_path: Path, *, run=_subprocess_run) -> tuple[ShellRunner, str]:
    credential = tmp_path / "auth.json"
    credential.write_text(json.dumps({"write": ["synthetic-cleanup-test-token"]}))
    credential.chmod(0o600)
    socket = f"pan-cleanup-ready-{os.getpid()}-{tmp_path.name}"
    return (
        ShellRunner(
            "http://127.0.0.1:9",
            auth_file=credential.name,
            secrets_dir=tmp_path,
            script_dir=tmp_path,
            tmux_socket=socket,
            run=run,
        ),
        socket,
    )


@pytest.mark.skipif(not shutil.which("tmux"), reason="needs tmux")
@pytest.mark.parametrize("attempt", range(5))
def test_immediate_raw_teardown_removes_snapshot(tmp_path: Path, attempt: int) -> None:
    # 2119: REQ-035.53.1
    runner, socket = _runner(tmp_path)
    try:
        sibling = f"panopticon-raw-{attempt}-sibling"
        subprocess.run(
            ["tmux", "-L", socket, "new-session", "-d", "-s", sibling, "sleep 30"], check=True
        )
        session = runner.spawn(f"raw-{attempt}", script="sleep 30")
        snapshots = list(tmp_path.glob("panopticon-service-auth-*.json"))
        assert len(snapshots) == 1
        assert not list(tmp_path.glob("panopticon-shell-ready-*"))
        subprocess.run(["tmux", "-L", socket, "kill-session", "-t", session], check=True)
        deadline = time.monotonic() + 5
        while snapshots[0].exists() and time.monotonic() < deadline:
            time.sleep(0.05)
        assert not snapshots[0].exists()
        subprocess.run(["tmux", "-L", socket, "has-session", "-t", f"={sibling}"], check=True)
    finally:
        subprocess.run(["tmux", "-L", socket, "kill-server"], capture_output=True, check=False)


@pytest.mark.skipif(not shutil.which("tmux"), reason="needs tmux")
def test_instant_success_is_not_reported_as_startup_failure(tmp_path: Path) -> None:
    # 2119: REQ-035.53.1
    runner, socket = _runner(tmp_path)
    try:
        assert runner.spawn("quick", script="true") == "panopticon-quick"
        deadline = time.monotonic() + 5
        while list(tmp_path.glob("panopticon-service-auth-*.json")) and time.monotonic() < deadline:
            time.sleep(0.05)
        assert not list(tmp_path.glob("panopticon-service-auth-*.json"))
        assert not list(tmp_path.glob("panopticon-shell-ready-*"))
    finally:
        subprocess.run(["tmux", "-L", socket, "kill-server"], capture_output=True, check=False)


@pytest.mark.skipif(not shutil.which("tmux"), reason="needs tmux")
@pytest.mark.parametrize("bootstrap", ["exit 1", "sleep 30"])
def test_failed_bootstrap_cleans_attempt_and_bounds_wait(tmp_path: Path, bootstrap: str) -> None:
    # 2119: REQ-035.53.2
    def launch_without_cleanup(args, **kwargs):
        command = list(args)
        if "new-session" in command:
            # Execute a real pane that fails or never initializes its cleanup owner.
            command[-1] = bootstrap
        return _subprocess_run(command, **kwargs)

    runner, socket = _runner(tmp_path, run=launch_without_cleanup)
    started = time.monotonic()
    try:
        subprocess.run(
            [
                "tmux",
                "-L",
                socket,
                "new-session",
                "-d",
                "-s",
                "panopticon-broken-sibling",
                "sleep 30",
            ],
            check=True,
        )
        # Force the spill path too, so failure must remove both kinds of temporary file.
        with pytest.raises(subprocess.CalledProcessError):
            runner.spawn("broken", script="x=: #" + "x" * 12_000)
        assert time.monotonic() - started < 15
        assert not runner.has_session("broken")
        assert runner.has_session("broken-sibling")
        assert not list(tmp_path.glob("panopticon-service-auth-*.json"))
        assert not list(tmp_path.glob("panopticon-shell-ready-*"))
        assert not (tmp_path / "panopticon-shell-broken.sh").exists()
    finally:
        subprocess.run(["tmux", "-L", socket, "kill-server"], capture_output=True, check=False)


def test_foreground_session_loss_removes_snapshot_without_daemon(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # 2119: REQ-035.53.3
    snapshot = tmp_path / "snapshot.json"
    snapshot.write_text("synthetic-token")
    monkeypatch.setattr(shell_liveness.threading.Thread, "start", lambda self: None)
    monkeypatch.setattr(shell_liveness, "_session_exists", lambda socket, session: False)
    shell_liveness.hold_shell_liveness(
        Namespace(
            snapshot=str(snapshot),
            socket="unused",
            session="gone",
            service_url="http://127.0.0.1:9",
            task_id="gone",
            runner_id="runner",
        )
    )
    assert not snapshot.exists()


@pytest.mark.skipif(not shutil.which("tmux"), reason="needs tmux")
def test_awaiting_callback_observes_ready_owner_and_failure_cleans_session(tmp_path: Path) -> None:
    # 2119: REQ-035.53.1
    # 2119: REQ-035.53.2
    runner, socket = _runner(tmp_path)
    observed_ready = False

    def fail_awaiting(phase: LifecyclePhase) -> None:
        nonlocal observed_ready
        if phase is LifecyclePhase.AWAITING:
            markers = list(tmp_path.glob("panopticon-shell-ready-*/ready"))
            assert len(markers) == 1
            assert markers[0].parent.stat().st_mode & 0o777 == 0o700
            assert list(tmp_path.glob("panopticon-service-auth-*.json"))
            observed_ready = True
            raise RuntimeError("progress callback failed")

    try:
        with pytest.raises(RuntimeError, match="progress callback failed"):
            runner.spawn("callback", script="sleep 30", progress=fail_awaiting)
        assert observed_ready
        assert not runner.has_session("callback")
        assert not list(tmp_path.glob("panopticon-service-auth-*.json"))
        assert not list(tmp_path.glob("panopticon-shell-ready-*"))
    finally:
        subprocess.run(["tmux", "-L", socket, "kill-server"], capture_output=True, check=False)
