# 分布式系统（distributed-systems）

> 领域前缀：`DIST` ｜ 上级索引：[knowledge/INDEX.md](../INDEX.md) ｜ 课程大纲：[curriculum/SYLLABUS.md](../../curriculum/SYLLABUS.md)

## 定位

研究多台机器通过网络协作时，在部分失败、延迟与时钟不可靠的条件下如何保持一致、可用、可扩展与可运维。

## 核心范围

- 分布式模型、时钟与逻辑时钟、Lamport Clock、Vector Clock
- CAP、BASE、一致性模型、复制、分片
- Raft、Paxos、Gossip、Leader Election
- 分布式事务：2PC、3PC、Saga；分布式锁、幂等、重试、缓存一致性
- 服务发现、API Gateway、负载均衡、消息队列、高可用、容灾、多区域部署
- 大规模系统设计：IM、Feed、搜索、支付、秒杀、多租户、游戏、实时协作等

## 编号示例（命名约定）

- `DIST-CLK-001 Lamport 与 Vector Clock`
- `DIST-CONS-001 一致性模型与 CAP`
- `DIST-RAFT-001 Raft 共识`
- `DIST-TX-001 分布式事务`

## 当前状态

- 当前暂无已建立的知识点文件；相关知识点（如 `DIST-CLK-001` 等编号示例仅表示命名约定，不代表已建文件）会在对应学习日准备时按模板创建，不预建空壳。

## 维护规则

- 新知识点在对应学习日正式准备时按 [KNOWLEDGE_POINT.md](../../templates/KNOWLEDGE_POINT.md) 建立，`mastery` 初始为 `L0`。
- 只有真实回答、实验、代码、变式或复习证据才能改变掌握等级与复习日期；等级同步到 [技能矩阵](../../profile/SKILL_MATRIX.md) 与 [复习队列](../../profile/REVIEW_QUEUE.md)。
- 全局依赖、前置知识与后续用途以 [KNOWLEDGE_GRAPH.md](../../curriculum/KNOWLEDGE_GRAPH.md) 为准；本页只说明领域范围与入口。
