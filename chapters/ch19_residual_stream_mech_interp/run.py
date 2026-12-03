#!/usr/bin/env python3
"""Runnable companion code entrypoint for Chapter 19: The Residual Stream Perspective and Mechanistic Interpretability."""
import importlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

def main():
    print("=" * 72)
    print("Chapter 19: The Residual Stream Perspective and Mechanistic Interpretability")
    print("Focus: Additive Residual Decomposition, QK/OV Circuits, Logit Lens and Patching")
    print("Core Module: src/09_mechanistic_interpretability.py")
    print("=" * 72)
    mod = importlib.import_module("src.09_mechanistic_interpretability")
    if hasattr(mod, "demo"):
        mod.demo()

if __name__ == "__main__":
    main()
