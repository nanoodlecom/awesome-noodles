"""Shared setup for the offline validate_*.py scripts."""

import json
import os
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("Run the checks without -O or PYTHONOPTIMIZE so assertions are enabled.")

ROOT = Path(__file__).resolve().parents[1]
SDK = Path(os.environ.get("NANOODLE_PY", ROOT.parent / "nanoodle-py")).expanduser().resolve()
for source in ("src/nanoodle/__init__.py", "tests/__init__.py", "tests/harness/__init__.py"):
    if not (SDK / source).is_file():
        raise SystemExit(
            f"Missing {SDK / source}. Check out nanoodle-py beside awesome-noodles "
            "or set NANOODLE_PY to its checkout. See CONTRIBUTING.md."
        )


def local_requests(event, args):
    """Catch accidental attempts to reach a provider before sending a request."""
    if event == "socket.getaddrinfo":
        host = args[0]
    elif event == "socket.connect":
        host = args[1][0]
    else:
        return
    if host != "127.0.0.1":
        raise RuntimeError(f"Expected a local mock server, got {host!r}")


sys.addaudithook(local_requests)
sys.path[:0] = [str(SDK), str(SDK / "src")]
from nanoodle import Workflow
from tests.harness import MockNanoGPT, chat_response, image_response, video_status


def graph_path(slug):
    return str(ROOT / "graphs" / f"{slug}.noodle-graph.json")


def read_graph(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))
