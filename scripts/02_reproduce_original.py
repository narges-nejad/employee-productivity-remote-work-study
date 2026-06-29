#!/usr/bin/env python3
"""Wrapper: reproduce original paper analysis (revision pipeline entry point)."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
subprocess.run(
    [sys.executable, str(ROOT / "code" / "paper_C" / "revision" / "02_reproduce_original.py")],
    check=True,
)
