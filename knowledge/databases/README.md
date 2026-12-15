# 数据库与存储（databases）

> 领域前缀：`DB` ｜ 上级索引：[knowledge/INDEX.md](../INDEX.md) ｜ 课程大纲：[curriculum/SYLLABUS.md](../../curriculum/SYLLABUS.md)

## 定位

研究数据如何持久化、建立索引、支持事务与隔离、解析优化并执行查询，以及缓存/消息系统如何构建可靠后端。

## 核心范围

- 存储结构：Page、Buffer Pool、Heap File、B+Tree、LSM-Tree、WAL、压缩、恢复
- 事务：ACID、隔离级别、MVCC、锁机制
- 查询：解析、优化、执行、Join 算法、索引
- 缓存、消息队列与投递语义；PostgreSQL、SQLite、MySQL、Redis、RocksDB
- 分布式数据库与向量数据库基础（与分布式/AI 交叉）

## 编号示例（命名约定）

- `DB-INDEX-001 B+Tree 索引`
- `DB-TX-001 事务与 ACID`
- `DB-MVCC-001 MVCC 与隔离级别`
- `DB-WAL-001 WAL 与恢复`

## 当前状态

- 当前暂无已建立的知识点文件；相关知识点（如 `DB-INDEX-001` 等编号示例仅表示命名约定，不代表已建文件）会在对应学习日准备时按模板创建，不预建空壳。

## 维护规则

- 新知识点在对应学习日正式准备时按 [KNOWLEDGE_POINT.md](../../templates/KNOWLEDGE_POINT.md) 建立，`mastery` 初始为 `L0`。
- 只有真实回答、实验、代码、变式或复习证据才能改变掌握等级与复习日期；等级同步到 [技能矩阵](../../profile/SKILL_MATRIX.md) 与 [复习队列](../../profile/REVIEW_QUEUE.md)。
- 全局依赖、前置知识与后续用途以 [KNOWLEDGE_GRAPH.md](../../curriculum/KNOWLEDGE_GRAPH.md) 为准；本页只说明领域范围与入口。
