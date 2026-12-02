"""The beginners notebook runs end to end, and its pinned checks hold.

The notebook needs the simulators (libRoadRunner, MaBoSS, the field engine) and marimo with wigglystuff, which are
not in the default environment. Where they are missing the test skips; it never passes without running the notebook.
"""

import subprocess
import sys
from pathlib import Path

import pytest

pytest.importorskip("marimo")
pytest.importorskip("wigglystuff")
pytest.importorskip("roadrunner")
pytest.importorskip("viva_maboss")

ROOT = Path(__file__).resolve().parents[1]
SENTINEL = "beginners: every check verified"


def test_beginners_notebook_runs_and_its_checks_hold():
    result = subprocess.run(
        [sys.executable, "-I", "notebooks/beginners.py"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=900,
    )
    assert result.returncode == 0, result.stderr[-3000:]
    assert SENTINEL in result.stdout, result.stdout[-2000:]
