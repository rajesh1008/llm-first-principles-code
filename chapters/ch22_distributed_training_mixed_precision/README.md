# Chapter 22: Distributed Training, ZeRO/FSDP and Mixed Precision

**Topics Covered:** ZeRO-1/2/3 VRAM Accounting, Megatron Parallelism and Pipeline Bubbles

## Run Offline
```bash
python3 chapters/ch22_distributed_training_mixed_precision/run.py
```

## Files
- **Core Module:** [`../../src/05_transformer_from_scratch.py`](../../src/05_transformer_from_scratch.py)
- **Tests:** Run `pytest -v tests/` from the repository root (64 passing unit tests).
