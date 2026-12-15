# 性能工程（performance）

> 领域前缀：`PERF` ｜ 上级索引：[knowledge/INDEX.md](../INDEX.md) ｜ 课程大纲：[curriculum/SYLLABUS.md](../../curriculum/SYLLABUS.md)

## 定位

用测量与模型代替猜测：理解 CPU/内存层次、并发、I/O 与网络如何影响延迟、吞吐、资源消耗，并做可复现的优化。

## 核心范围

- Benchmark 设计、测量噪声、统计与可复现实验
- Profiling、火焰图、CPU/内存/锁争用分析
- 局部性、数据布局、缓存友好、SIMD 基础
- 并发与异步性能、线程池、内存池/对象池、零拷贝
- 容量规划、SLO/SLA、性能建模与权衡

## 编号示例（命名约定）

- `PERF-BENCH-001 可复现基准与测量`
- `PERF-PROF-001 Profiling 与瓶颈定位`
- `PERF-CACHE-001 缓存友好设计`
- `PERF-CAP-001 容量规划`

## 当前状态

- 当前暂无已建立的知识点文件；相关知识点（如 `PERF-BENCH-001` 等编号示例仅表示命名约定，不代表已建文件）会在对应学习日准备时按模板创建，不预建空壳。

## 维护规则

- 新知识点在对应学习日正式准备时按 [KNOWLEDGE_POINT.md](../../templates/KNOWLEDGE_POINT.md) 建立，`mastery` 初始为 `L0`。
- 只有真实回答、实验、代码、变式或复习证据才能改变掌握等级与复习日期；等级同步到 [技能矩阵](../../profile/SKILL_MATRIX.md) 与 [复习队列](../../profile/REVIEW_QUEUE.md)。
- 全局依赖、前置知识与后续用途以 [KNOWLEDGE_GRAPH.md](../../curriculum/KNOWLEDGE_GRAPH.md) 为准；本页只说明领域范围与入口。
