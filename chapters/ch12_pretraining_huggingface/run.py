#!/usr/bin/env python3
"""Runnable companion code entrypoint for Chapter 12: Pre-Training Paradigms and the HuggingFace Ecosystem."""
import importlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

def main():
    print("=" * 72)
    print("Chapter 12: Pre-Training Paradigms and the HuggingFace Ecosystem")
    print("Focus: Bidirectional, Causal and Prefix Masks, MLM Corruption and Pre-Training")
    print("Core Module: src/05_transformer_from_scratch.py")
    print("=" * 72)
    mod = importlib.import_module("src.05_transformer_from_scratch")
    if hasattr(mod, "demo"):
        mod.demo()

if __name__ == "__main__":
    main()
