#!/usr/bin/env python3
"""Runnable companion code entrypoint for Chapter 22: Distributed Training, ZeRO/FSDP and Mixed Precision."""
import importlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

def main():
    print("=" * 72)
    print("Chapter 22: Distributed Training, ZeRO/FSDP and Mixed Precision")
    print("Focus: ZeRO-1/2/3 VRAM Accounting, Megatron Parallelism and Pipeline Bubbles")
    print("Core Module: src/05_transformer_from_scratch.py")
    print("=" * 72)
    mod = importlib.import_module("src.05_transformer_from_scratch")
    if hasattr(mod, "demo"):
        mod.demo()

if __name__ == "__main__":
    main()
