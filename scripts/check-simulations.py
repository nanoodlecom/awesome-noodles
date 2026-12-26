#!/usr/bin/env python3
"""Run each recipe simulation in an empty directory with no stored credentials."""

import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SDK = Path(os.environ.get("NANOODLE_PY", ROOT.parent / "nanoodle-py")).expanduser().resolve()


def simulate(script):
    with tempfile.TemporaryDirectory(prefix="recipe-") as scratch:
        env = {
            "PATH": os.environ["PATH"],
            "HOME": scratch,
            "TMPDIR": scratch,
            "NANOODLE_PY": str(SDK),
            "PYTHONPATH": str(ROOT / "test"),
            "PYTHONUTF8": "1",
        }
        try:
            proc = subprocess.run(
                [sys.executable, "-B", str(script)], cwd=scratch, env=env,
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                text=True, encoding="utf-8", timeout=90,
            )
        except subprocess.TimeoutExpired:
            print(f"{script.name} exceeded 90 seconds", flush=True)
            return False
        if proc.returncode:
            print(f"{script.name} failed\n{proc.stdout}", flush=True)
            return False
        print(f"{script.name} passed", flush=True)
        return True


def main():
    scripts = sorted((ROOT / "test").glob("validate_*.py"))
    if not scripts:
        raise SystemExit("No recipe simulations found")
    archived = sorted((ROOT / "experiments" / "model-checks").glob("validate_*.py"))
    failed = [s.name for s in scripts + archived if not simulate(s)]
    if failed:
        raise SystemExit(f"{len(failed)} simulations failed: {', '.join(failed)}")
    print(f"{len(scripts)} recipe and {len(archived)} archived simulations passed with local responses.")


if __name__ == "__main__":
    main()
