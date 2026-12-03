# Large Language Models: From First Principles to Frontier Systems (Companion Code)

Complete, deterministic, offline-runnable chapter-wise Python and PyTorch companion code, six Jupyter notebooks, 200 Anki flashcards, and a 64-test `pytest` verification suite accompanying *Large Language Models: From First Principles to Frontier Systems* by **Rajesh Ranjan Mahapatra**.

## Quick Setup and Verification

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Run all 14 core PyTorch/Python modules offline on CPU/MPS
python3 run_all_demos.py
python3 run_advanced_demos.py

# Run complete 64-test verification suite
pytest -v tests/
```

## Chapter-Wise Code Directory (Chapters 01 to 32)

| Ch | Chapter and Runnable Entrypoint | Core Module | Notebook |
|---:|---|---|---|
| 01 | [Chapter 01: The Landscape of Large Language Models and NLP Foundations](chapters/ch01_nlp_foundations/) | [`src/01_statistical_lm.py`](src/01_statistical_lm.py) | [`Lab01_Statistical_LMs_and_Tokenization.ipynb`](notebooks/Lab01_Statistical_LMs_and_Tokenization.ipynb) |
| 02 | [Chapter 02: Mathematical and Machine Learning Foundations for LLMs](chapters/ch02_math_ml_refresher/) | [`src/01_statistical_lm.py`](src/01_statistical_lm.py) | [`Lab01_Statistical_LMs_and_Tokenization.ipynb`](notebooks/Lab01_Statistical_LMs_and_Tokenization.ipynb) |
| 03 | [Chapter 03: Statistical Language Models, Smoothing and Perplexity](chapters/ch03_statistical_lms_perplexity/) | [`src/01_statistical_lm.py`](src/01_statistical_lm.py) | [`Lab01_Statistical_LMs_and_Tokenization.ipynb`](notebooks/Lab01_Statistical_LMs_and_Tokenization.ipynb) |
| 04 | [Chapter 04: Deep Learning Foundations and PyTorch Mechanics](chapters/ch04_deep_learning_pytorch/) | [`src/02_word_embeddings.py`](src/02_word_embeddings.py) | [`Lab02_Word_Embeddings_Word2Vec_GloVe.ipynb`](notebooks/Lab02_Word_Embeddings_Word2Vec_GloVe.ipynb) |
| 05 | [Chapter 05: Static Word Representations: Word2Vec, fastText and GloVe](chapters/ch05_word_embeddings/) | [`src/02_word_embeddings.py`](src/02_word_embeddings.py) | [`Lab02_Word_Embeddings_Word2Vec_GloVe.ipynb`](notebooks/Lab02_Word_Embeddings_Word2Vec_GloVe.ipynb) |
| 06 | [Chapter 06: Subword Tokenization: BPE, WordPiece, Unigram and SentencePiece](chapters/ch06_subword_tokenization/) | [`src/03_tokenization.py`](src/03_tokenization.py) | [`Lab01_Statistical_LMs_and_Tokenization.ipynb`](notebooks/Lab01_Statistical_LMs_and_Tokenization.ipynb) |
| 07 | [Chapter 07: Neural Language Models: CNNs, RNNs, LSTMs and GRUs](chapters/ch07_neural_lms_rnn_lstm_gru/) | [`src/04_seq2seq_attention_decoding.py`](src/04_seq2seq_attention_decoding.py) | [`Lab03_Seq2Seq_Attention_and_Decoding.ipynb`](notebooks/Lab03_Seq2Seq_Attention_and_Decoding.ipynb) |
| 08 | [Chapter 08: Sequence-to-Sequence Architectures and Decoding Strategies](chapters/ch08_seq2seq_and_decoding/) | [`src/04_seq2seq_attention_decoding.py`](src/04_seq2seq_attention_decoding.py) | [`Lab03_Seq2Seq_Attention_and_Decoding.ipynb`](notebooks/Lab03_Seq2Seq_Attention_and_Decoding.ipynb) |
| 09 | [Chapter 09: Attention in Sequence-to-Sequence Models](chapters/ch09_seq2seq_attention/) | [`src/04_seq2seq_attention_decoding.py`](src/04_seq2seq_attention_decoding.py) | [`Lab03_Seq2Seq_Attention_and_Decoding.ipynb`](notebooks/Lab03_Seq2Seq_Attention_and_Decoding.ipynb) |
| 10 | [Chapter 10: The Transformer Architecture: Attention, Positional Encoding and Normalization](chapters/ch10_transformer_architecture/) | [`src/05_transformer_from_scratch.py`](src/05_transformer_from_scratch.py) | [`Lab04_Transformer_From_Scratch_PyTorch.ipynb`](notebooks/Lab04_Transformer_From_Scratch_PyTorch.ipynb) |
| 11 | [Chapter 11: Building a Transformer from Scratch in PyTorch](chapters/ch11_transformer_pytorch/) | [`src/05_transformer_from_scratch.py`](src/05_transformer_from_scratch.py) | [`Lab04_Transformer_From_Scratch_PyTorch.ipynb`](notebooks/Lab04_Transformer_From_Scratch_PyTorch.ipynb) |
| 12 | [Chapter 12: Pre-Training Paradigms and the HuggingFace Ecosystem](chapters/ch12_pretraining_huggingface/) | [`src/05_transformer_from_scratch.py`](src/05_transformer_from_scratch.py) | [`Lab04_Transformer_From_Scratch_PyTorch.ipynb`](notebooks/Lab04_Transformer_From_Scratch_PyTorch.ipynb) |
| 13 | [Chapter 13: Instruction Tuning, Prompt-Based Learning and Prompt Sensitivity](chapters/ch13_instruction_tuning_prompting/) | [`src/07_rlhf_dpo_alignment.py`](src/07_rlhf_dpo_alignment.py) | [`Lab05_PEFT_LoRA_Quantization_and_DPO.ipynb`](notebooks/Lab05_PEFT_LoRA_Quantization_and_DPO.ipynb) |
| 14 | [Chapter 14: Alignment of Language Models: RLHF, PPO and DPO](chapters/ch14_alignment_rlhf_ppo_dpo/) | [`src/07_rlhf_dpo_alignment.py`](src/07_rlhf_dpo_alignment.py) | [`Lab05_PEFT_LoRA_Quantization_and_DPO.ipynb`](notebooks/Lab05_PEFT_LoRA_Quantization_and_DPO.ipynb) |
| 15 | [Chapter 15: Parameter-Efficient Fine-Tuning and Model Compression](chapters/ch15_peft_lora_compression/) | [`src/06_peft_lora_compression.py`](src/06_peft_lora_compression.py) | [`Lab05_PEFT_LoRA_Quantization_and_DPO.ipynb`](notebooks/Lab05_PEFT_LoRA_Quantization_and_DPO.ipynb) |
| 16 | [Chapter 16: Open-Book Question Answering and Retrieval-Augmented Generation](chapters/ch16_open_book_qa_rag/) | [`src/08_rag_and_kg_embeddings.py`](src/08_rag_and_kg_embeddings.py) | [`Lab06_RAG_Knowledge_Graphs_and_MechInterp.ipynb`](notebooks/Lab06_RAG_Knowledge_Graphs_and_MechInterp.ipynb) |
| 17 | [Chapter 17: Knowledge Graphs, Completion and Translation/Rotation Models](chapters/ch17_knowledge_graphs_transe_rotate/) | [`src/08_rag_and_kg_embeddings.py`](src/08_rag_and_kg_embeddings.py) | [`Lab06_RAG_Knowledge_Graphs_and_MechInterp.ipynb`](notebooks/Lab06_RAG_Knowledge_Graphs_and_MechInterp.ipynb) |
| 18 | [Chapter 18: Multiplicative, Hierarchical and Temporal Knowledge Graphs](chapters/ch18_multiplicative_hierarchical_temporal_kgs/) | [`src/08_rag_and_kg_embeddings.py`](src/08_rag_and_kg_embeddings.py) | [`Lab06_RAG_Knowledge_Graphs_and_MechInterp.ipynb`](notebooks/Lab06_RAG_Knowledge_Graphs_and_MechInterp.ipynb) |
| 19 | [Chapter 19: The Residual Stream Perspective and Mechanistic Interpretability](chapters/ch19_residual_stream_mech_interp/) | [`src/09_mechanistic_interpretability.py`](src/09_mechanistic_interpretability.py) | [`Lab06_RAG_Knowledge_Graphs_and_MechInterp.ipynb`](notebooks/Lab06_RAG_Knowledge_Graphs_and_MechInterp.ipynb) |
| 20 | [Chapter 20: Frontier Model Families, Responsible AI and Future Directions](chapters/ch20_frontier_llms_responsible_ai/) | [`src/14_eval_judge_and_redteam.py`](src/14_eval_judge_and_redteam.py) | n/a |
| 21 | [Chapter 21: Data Engineering, Curation, Deduplication and Scaling Laws](chapters/ch21_data_engineering_scaling_laws/) | [`src/01_statistical_lm.py`](src/01_statistical_lm.py) | n/a |
| 22 | [Chapter 22: Distributed Training, ZeRO/FSDP and Mixed Precision](chapters/ch22_distributed_training_mixed_precision/) | [`src/05_transformer_from_scratch.py`](src/05_transformer_from_scratch.py) | n/a |
| 23 | [Chapter 23: Modern Attention, FlashAttention, GQA/MLA and Sparse MoE](chapters/ch23_modern_attention_flash_moe/) | [`src/10_moe_flash_kvcache.py`](src/10_moe_flash_kvcache.py) | n/a |
| 24 | [Chapter 24: High-Throughput Inference, KV Cache, PagedAttention and Speculative Decoding](chapters/ch24_inference_vllm_speculative/) | [`src/10_moe_flash_kvcache.py`](src/10_moe_flash_kvcache.py) | n/a |
| 25 | [Chapter 25: Test-Time Compute, Reasoning Models and GRPO](chapters/ch25_test_time_compute_grpo/) | [`src/11_grpo_and_test_time_compute.py`](src/11_grpo_and_test_time_compute.py) | n/a |
| 26 | [Chapter 26: Tool Use, Function Calling, MCP and Autonomous Agents](chapters/ch26_tool_use_mcp_agents/) | [`src/12_agent_tools_and_graphrag.py`](src/12_agent_tools_and_graphrag.py) | n/a |
| 27 | [Chapter 27: Production RAG and GraphRAG Engineering](chapters/ch27_production_rag_graphrag/) | [`src/12_agent_tools_and_graphrag.py`](src/12_agent_tools_and_graphrag.py) | n/a |
| 28 | [Chapter 28: Multimodal Foundation Models: Vision, Audio and Video](chapters/ch28_multimodal_vlms_audio_video/) | [`src/13_multimodal_clip_and_ssm.py`](src/13_multimodal_clip_and_ssm.py) | n/a |
| 29 | [Chapter 29: Comprehensive LLM Evaluation Science](chapters/ch29_llm_evaluation_science/) | [`src/14_eval_judge_and_redteam.py`](src/14_eval_judge_and_redteam.py) | n/a |
| 30 | [Chapter 30: LLM Security, Adversarial Attacks and Red-Teaming](chapters/ch30_llm_security_red_teaming/) | [`src/14_eval_judge_and_redteam.py`](src/14_eval_judge_and_redteam.py) | n/a |
| 31 | [Chapter 31: Beyond Vanilla Transformers: SSMs, Mamba and Diffusion LMs](chapters/ch31_beyond_transformers_ssm_mamba/) | [`src/13_multimodal_clip_and_ssm.py`](src/13_multimodal_clip_and_ssm.py) | n/a |
| 32 | [Chapter 32: Enterprise LLMOps, Unit Economics and Governance](chapters/ch32_enterprise_llmops_governance/) | [`src/14_eval_judge_and_redteam.py`](src/14_eval_judge_and_redteam.py) | n/a |
