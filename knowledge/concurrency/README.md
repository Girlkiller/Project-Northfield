# 并发（concurrency）

> 领域前缀：`CONC` ｜ 上级索引：[knowledge/INDEX.md](../INDEX.md) ｜ 课程大纲：[curriculum/SYLLABUS.md](../../curriculum/SYLLABUS.md)

## 定位

研究多个执行流共享资源时的正确性、性能与可理解性；核心不是“会开线程”，而是理解交错、可见性、原子性与等待关系。

## 核心范围

- 线程、锁、条件变量、信号量、死锁
- 原子操作、内存模型、内存屏障
- 并发数据结构、Lock-Free 基础
- 线程池、Event Loop、异步任务、取消与超时
- 并发正确性测试与性能分析（与 OS、性能交叉）

## 编号示例（命名约定）

- `CONC-LOCK-001 锁与死锁`
- `CONC-ATOMIC-001 原子操作与内存模型`
- `CONC-POOL-001 线程池`
- `CONC-ASYNC-001 异步 I/O 与 Event Loop`

## 当前状态

- 当前暂无已建立的知识点文件；相关知识点（如 `CONC-LOCK-001` 等编号示例仅表示命名约定，不代表已建文件）会在对应学习日准备时按模板创建，不预建空壳。

## 维护规则

- 新知识点在对应学习日正式准备时按 [KNOWLEDGE_POINT.md](../../templates/KNOWLEDGE_POINT.md) 建立，`mastery` 初始为 `L0`。
- 只有真实回答、实验、代码、变式或复习证据才能改变掌握等级与复习日期；等级同步到 [技能矩阵](../../profile/SKILL_MATRIX.md) 与 [复习队列](../../profile/REVIEW_QUEUE.md)。
- 全局依赖、前置知识与后续用途以 [KNOWLEDGE_GRAPH.md](../../curriculum/KNOWLEDGE_GRAPH.md) 为准；本页只说明领域范围与入口。
