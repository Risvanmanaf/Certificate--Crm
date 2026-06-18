import os
import shutil
import socket
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
FRONTEND_DIR = ROOT / "frontend"
BACKEND_DIR = ROOT / "backend"
FRONTEND_DIST = FRONTEND_DIR / "dist"
BACKEND_STORAGE = BACKEND_DIR / "storage"


def run(command, cwd=None, env=None):
    print(f"\n> {' '.join(str(part) for part in command)}")
    completed = subprocess.run(command, cwd=cwd, env=env)
    if completed.returncode != 0:
        raise SystemExit(completed.returncode)


def find_python():
    candidates = [
        BACKEND_DIR / "venv" / "Scripts" / "python.exe",
        ROOT / "env" / "Scripts" / "python.exe",
        ROOT / "venv" / "Scripts" / "python.exe",
    ]
    for candidate in candidates:
        if candidate.exists():
            return str(candidate)
    return sys.executable


def find_npm():
    npm = shutil.which("npm.cmd") or shutil.which("npm")
    if not npm:
        raise SystemExit("npm was not found. Install Node.js, then run this command again.")
    return npm


def first_free_port(preferred_ports):
    for port in preferred_ports:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                sock.bind(("127.0.0.1", port))
            except OSError:
                continue
            return port
    raise SystemExit("No free localhost port found. Close other servers and try again.")


def ensure_backend_dependencies(python_exe):
    check = subprocess.run(
        [python_exe, "-c", "import fastapi, uvicorn, sqlalchemy, reportlab, qrcode"],
        cwd=BACKEND_DIR,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    if check.returncode == 0:
        return
    print("\nBackend dependencies are missing. Installing them now...")
    run([python_exe, "-m", "pip", "install", "-r", "requirements.txt"], cwd=BACKEND_DIR)


def build_frontend(npm):
    if not (FRONTEND_DIR / "node_modules").exists():
        print("\nFrontend dependencies are missing. Installing them now...")
        run([npm, "install"], cwd=FRONTEND_DIR)
    run([npm, "run", "build"], cwd=FRONTEND_DIR)


def main():
    if not FRONTEND_DIR.exists() or not BACKEND_DIR.exists():
        raise SystemExit("Run this from the project root: c:\\certifates")

    npm = find_npm()
    python_exe = find_python()
    ensure_backend_dependencies(python_exe)
    build_frontend(npm)

    BACKEND_STORAGE.mkdir(parents=True, exist_ok=True)

    port = first_free_port([8000, 8001, 8010, 8020, 8080, 5000, 5173])
    env = os.environ.copy()
    env.setdefault("FRONTEND_DIST_DIR", str(FRONTEND_DIST))
    env.setdefault("STORAGE_DIR", str(BACKEND_STORAGE))

    print("\nCRM is starting.")
    print(f"Open this link in your browser: http://127.0.0.1:{port}/#offers")
    print("Keep this window open while using the CRM. Press Ctrl+C to stop.\n")

    subprocess.run(
        [
            python_exe,
            "-m",
            "uvicorn",
            "app.main:app",
            "--host",
            "127.0.0.1",
            "--port",
            str(port),
        ],
        cwd=BACKEND_DIR,
        env=env,
    )


if __name__ == "__main__":
    main()
