"""One-click local desktop launcher for QuantaAtlas."""

from __future__ import annotations

import ctypes
import os
from pathlib import Path
import subprocess
import sys
import time
import urllib.error
import urllib.request
import webbrowser

ROOT = Path(__file__).resolve().parents[1]
BACKEND_DIR = ROOT / "backend"
DATA_DIR = BACKEND_DIR / "data"
APP_PROFILE_DIR = (
    Path(os.environ.get("LOCALAPPDATA", str(DATA_DIR)))
    / "QuantaAtlas"
    / "app-window-profile"
)
LOG_FILE = DATA_DIR / "launcher.log"
PID_FILE = DATA_DIR / "server.pid"
HEALTH_URL = "http://127.0.0.1:8000/api/health"
APP_URL = "http://127.0.0.1:8000/"

BROWSER_CANDIDATES = (
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
)


def _http_ok(url: str, timeout: float = 1.5) -> bool:
    """Return True if GET on url succeeds with HTTP 200."""
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            return resp.status == 200
    except (urllib.error.URLError, OSError, ValueError):
        return False


def is_server_healthy(timeout: float = 1.5) -> bool:
    """Return True if the local QuantaAtlas backend responds HTTP 200 on /api/health."""
    return _http_ok(HEALTH_URL, timeout=timeout)


def is_app_ready(timeout: float = 1.5) -> bool:
    """Return True if both /api/health and the main SPA endpoint return HTTP 200."""
    return is_server_healthy(timeout=timeout) and _http_ok(APP_URL, timeout=timeout)


def find_browser() -> Path | None:
    """Return the first installed Edge or Chrome executable, or None."""
    for candidate in BROWSER_CANDIDATES:
        if candidate.is_file():
            return candidate
    return None


def show_error(message: str) -> None:
    """Display an error dialog on Windows or print to stderr."""
    user32 = getattr(ctypes, "windll", None)
    if user32 is not None and hasattr(user32, "user32"):
        user32.user32.MessageBoxW(None, message, "QuantaAtlas", 0x10)
    else:
        print(message, file=sys.stderr)


def _terminate_proc(proc: subprocess.Popen[bytes] | None) -> None:
    """Terminate a spawned subprocess cleanly if still running."""
    if proc is not None and proc.poll() is None:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait(timeout=5)


def start_backend_if_needed(
    timeout_seconds: float = 25.0,
) -> tuple[subprocess.Popen[bytes] | None, str | None]:
    """Start detached uvicorn on port 8000 unless already ready, returning (proc, error)."""
    if is_app_ready():
        return None, None

    python_exe = BACKEND_DIR / ".venv" / "Scripts" / "python.exe"
    if not python_exe.is_file():
        return None, f"No se encontró el entorno Python en {python_exe}."

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    env = {**os.environ, "AUTH_MODE": os.environ.get("AUTH_MODE", "local")}
    creationflags = getattr(subprocess, "CREATE_NO_WINDOW", 0) | getattr(
        subprocess, "CREATE_NEW_PROCESS_GROUP", 0
    )

    log_handle = LOG_FILE.open("ab")
    try:
        proc = subprocess.Popen(
            [
                str(python_exe),
                "-m",
                "uvicorn",
                "app.main:app",
                "--host",
                "127.0.0.1",
                "--port",
                "8000",
            ],
            cwd=str(BACKEND_DIR),
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=log_handle,
            stderr=subprocess.STDOUT,
            creationflags=creationflags,
        )
    finally:
        log_handle.close()

    PID_FILE.write_text(str(proc.pid), encoding="utf-8")

    deadline = time.monotonic() + timeout_seconds
    while time.monotonic() < deadline:
        if proc.poll() is not None:
            _terminate_proc(proc)
            PID_FILE.unlink(missing_ok=True)
            return (
                None,
                f"El servidor local se cerró al iniciar (código {proc.returncode}). Revisa {LOG_FILE}.",
            )
        if is_app_ready():
            return proc, None
        time.sleep(0.3)

    _terminate_proc(proc)
    PID_FILE.unlink(missing_ok=True)
    return (
        None,
        f"El servidor local no respondió tras {int(timeout_seconds)}s. Revisa {LOG_FILE}.",
    )


def stop_detached_server() -> int:
    """Stop the detached backend server recorded in PID_FILE and verify port 8000 closes."""
    if PID_FILE.is_file():
        raw_pid = PID_FILE.read_text(encoding="utf-8").strip()
        if raw_pid.isdigit():
            subprocess.run(
                ["taskkill", "/PID", raw_pid, "/T", "/F"],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
                check=False,
            )
        PID_FILE.unlink(missing_ok=True)

    deadline = time.monotonic() + 5.0
    while time.monotonic() < deadline and is_server_healthy(timeout=0.5):
        time.sleep(0.2)

    if is_server_healthy(timeout=0.5):
        return 1
    return 0


def launch_browser_window() -> None:
    """Open QuantaAtlas in a standalone Edge/Chrome app window without blocking."""
    browser = find_browser()
    if browser is not None:
        APP_PROFILE_DIR.mkdir(parents=True, exist_ok=True)
        subprocess.Popen(
            [
                str(browser),
                f"--app={APP_URL}",
                f"--user-data-dir={APP_PROFILE_DIR}",
                "--no-first-run",
                "--no-default-browser-check",
                "--disable-background-mode",
            ],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0),
        )
    else:
        webbrowser.open(APP_URL)


def run_self_test() -> int:
    """Start detached server, verify /api/health and /, verify PID file, then stop cleanly."""
    _, error = start_backend_if_needed()
    if error is not None:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1

    if not is_app_ready():
        stop_detached_server()
        print("ERROR: /api/health or / did not return 200", file=sys.stderr)
        return 1

    if not PID_FILE.is_file():
        stop_detached_server()
        print("ERROR: PID_FILE was not created", file=sys.stderr)
        return 1

    browser = find_browser()
    print("OK: server started and healthy")
    print(f"Browser: {browser if browser is not None else 'fallback webbrowser'}")

    stop_code = stop_detached_server()
    if stop_code != 0 or is_server_healthy(timeout=0.5):
        print("ERROR: port 8000 remained active after stopping server", file=sys.stderr)
        return 1

    print("OK: port 8000 stopped cleanly")
    return 0


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for QuantaAtlas desktop launcher."""
    args = argv if argv is not None else sys.argv[1:]
    if "--self-test" in args:
        return run_self_test()
    if "--stop" in args:
        return stop_detached_server()

    _, error = start_backend_if_needed()
    if error is not None:
        show_error(error)
        return 1

    if "--start-only" in args:
        return 0

    launch_browser_window()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
