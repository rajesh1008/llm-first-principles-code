# Chapter 24: High-Throughput Inference, KV Cache, PagedAttention and Speculative Decoding

**Topics Covered:** Incremental KV Cache Speedup, PagedAttention Blocks and Speculative Decoding

## Run Offline
```bash
python3 chapters/ch24_inference_vllm_speculative/run.py
```

## Files
- **Core Module:** [`../../src/10_moe_flash_kvcache.py`](../../src/10_moe_flash_kvcache.py)
- **Tests:** Run `pytest -v tests/` from the repository root (64 passing unit tests).
