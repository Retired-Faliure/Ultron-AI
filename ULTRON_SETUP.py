"""Create a local virtual environment and install the repository dependencies.

This script intentionally does not download or execute code from a third-party
repository. Review dependencies before installing them.
"""
from __future__ import annotations

import subprocess
import sys
import venv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VENV = ROOT / ".venv"
PYTHON = VENV / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")


def run(*args: str) -> None:
    print("+", " ".join(args), flush=True)
    subprocess.run(args, cwd=ROOT, check=True)


def main() -> int:
    if sys.version_info < (3, 10):
        print("ULTRON requires Python 3.10 or newer.", file=sys.stderr)
        return 2
    if not VENV.exists():
        print(f"Creating virtual environment: {VENV}")
        venv.EnvBuilder(with_pip=True).create(VENV)
    run(str(PYTHON), "-m", "pip", "install", "--upgrade", "pip")
    run(str(PYTHON), "-m", "pip", "install", "-r", str(ROOT / "requirements.txt"))
    print("\nSetup complete. Activate .venv, configure config/api_keys.json, then run python main.py.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
