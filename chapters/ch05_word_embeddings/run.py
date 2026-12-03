#!/usr/bin/env python3
"""Runnable companion code entrypoint for Chapter 05: Static Word Representations: Word2Vec, fastText and GloVe."""
import importlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

def main():
    print("=" * 72)
    print("Chapter 05: Static Word Representations: Word2Vec, fastText and GloVe")
    print("Focus: Skip-gram with Negative Sampling (SGNS), GloVe WLS and 3CosAdd Analogies")
    print("Core Module: src/02_word_embeddings.py")
    print("=" * 72)
    mod = importlib.import_module("src.02_word_embeddings")
    if hasattr(mod, "demo"):
        mod.demo()

if __name__ == "__main__":
    main()
