# 大语言模型（large-language-models）

> 领域前缀：`LLM` ｜ 上级索引：[knowledge/INDEX.md](../INDEX.md) ｜ 课程大纲：[curriculum/SYLLABUS.md](../../curriculum/SYLLABUS.md)

## 定位

研究现代语言模型从文本分词、Transformer 表示、预训练/微调/对齐到高效推理与部署的完整机制与工程。

## 核心范围

- Tokenizer、BPE、Embedding、Positional Encoding、RoPE
- Self-Attention、Multi-Head Attention、Transformer Decoder、GPT、MoE
- 预训练、指令微调 SFT、LoRA、QLoRA、RLHF、DPO
- 模型推理、Sampling、KV Cache、Flash Attention、Quantization、Speculative Decoding
- GPU 并行计算、CUDA 基础、分布式训练、模型部署、推理引擎

## 编号示例（命名约定）

- `LLM-TOK-001 Tokenizer 与 BPE`
- `LLM-ATTN-001 Self-Attention 与多头注意力`
- `LLM-KV-001 KV Cache`
- `LLM-QUANT-001 量化推理`

## 当前状态

- 当前暂无已建立的知识点文件；相关知识点（如 `LLM-TOK-001` 等编号示例仅表示命名约定，不代表已建文件）会在对应学习日准备时按模板创建，不预建空壳。

## 维护规则

- 新知识点在对应学习日正式准备时按 [KNOWLEDGE_POINT.md](../../templates/KNOWLEDGE_POINT.md) 建立，`mastery` 初始为 `L0`。
- 只有真实回答、实验、代码、变式或复习证据才能改变掌握等级与复习日期；等级同步到 [技能矩阵](../../profile/SKILL_MATRIX.md) 与 [复习队列](../../profile/REVIEW_QUEUE.md)。
- 全局依赖、前置知识与后续用途以 [KNOWLEDGE_GRAPH.md](../../curriculum/KNOWLEDGE_GRAPH.md) 为准；本页只说明领域范围与入口。
