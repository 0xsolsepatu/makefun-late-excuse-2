"""Deterministic tests for main.py.

Run: python3 -m pytest tests/ -q   (or: python3 tests/test_main.py)
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED = "I got stuck behind a funeral procession for my own punctuality."


def run_main() -> Path:
    out = Path("/output/entry.txt")
    if out.exists():
        out.unlink()
    subprocess.run(
        [sys.executable, str(ROOT / "main.py")],
        check=True,
        cwd=str(ROOT),
    )
    return out


def test_writes_expected_line():
    out = run_main()
    assert out.read_text(encoding="utf-8") == EXPECTED


def test_gate_one_line_1_to_200_chars():
    out = run_main()
    text = out.read_text(encoding="utf-8")
    assert 1 <= len(text) <= 200
    assert "\n" not in text
    assert text.strip() == text


def test_deterministic_byte_identical():
    first = run_main().read_bytes()
    second = run_main().read_bytes()
    assert first == second


if __name__ == "__main__":
    test_writes_expected_line()
    test_gate_one_line_1_to_200_chars()
    test_deterministic_byte_identical()
    print("all tests passed")
