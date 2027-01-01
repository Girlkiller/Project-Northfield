# 计算机组成与体系结构（computer-architecture）

> 领域前缀：`CS` ｜ 上级索引：[knowledge/INDEX.md](../INDEX.md) ｜ 课程大纲：[curriculum/SYLLABUS.md](../../curriculum/SYLLABUS.md)

## 定位

研究数据如何表示、逻辑门如何构建计算与存储、CPU 如何执行指令、内存层次如何决定性能；是理解一切软件运行的硬件基础。

## 核心范围

- 数据表示：二进制/十六进制、补码、整数溢出、IEEE 754、位运算
- 数字逻辑：布尔代数、逻辑门、组合逻辑、加法器、时序逻辑、寄存器
- 处理器：PC、ALU、ISA、汇编、指令周期、流水线、分支预测、乱序执行、SIMD
- 存储层次：地址空间、字节序、Cache、一致性、总线、中断、DMA
- GPU 基础与并行计算直觉

## 编号示例（命名约定）

- `CS-BIN-001 二进制与十六进制`
- `CS-LOGIC-001 布尔代数`
- `CS-CPU-010 Mini CPU 综合实验`
- `CS-MEM-005 高速缓存 Cache`

## 当前状态

- 已建立：`CS-ARCH-001 计算机系统全景` — [CS-ARCH-001-computer-system-overview.md](CS-ARCH-001-computer-system-overview.md)（对应 [Day 001](../../daily/month-01/day-001/README.md)，`COMPLETED`，掌握等级 **L2（首次巩固期）**；最近复习 2027-01-01，补正后完成但非独立通过，下次短间隔独立复测 2027-01-02）。
- 已建立（课程准备）：`CS-BIN-001 二进制与十六进制` — [CS-BIN-001-binary-and-hexadecimal.md](CS-BIN-001-binary-and-hexadecimal.md)（对应 [Day 002](../../daily/month-01/day-002/README.md)，`IN_PROGRESS`，`status: prepared`、**L0（尚未学习 / 无证据）**；已有学习过程与小检查，但无核心评估证据）。
- 已建立（课程准备）：`CS-BIN-002 位、字节与数据表示` — [CS-BIN-002-bits-bytes-data-representation.md](CS-BIN-002-bits-bytes-data-representation.md)（对应 [Day 002](../../daily/month-01/day-002/README.md)，`IN_PROGRESS`，`status: prepared`、**L0（尚未学习 / 无证据）**；已有学习过程与小检查，但无核心评估证据）。
- M01 其余计算机组成知识点已登记在 [知识依赖图](../../curriculum/KNOWLEDGE_GRAPH.md)，对应学习日准备时再建立知识文件。

## 维护规则

- 新知识点在对应学习日正式准备时按 [KNOWLEDGE_POINT.md](../../templates/KNOWLEDGE_POINT.md) 建立，`mastery` 初始为 `L0`。
- 只有真实回答、实验、代码、变式或复习证据才能改变掌握等级与复习日期；等级同步到 [技能矩阵](../../profile/SKILL_MATRIX.md) 与 [复习队列](../../profile/REVIEW_QUEUE.md)。
- 全局依赖、前置知识与后续用途以 [KNOWLEDGE_GRAPH.md](../../curriculum/KNOWLEDGE_GRAPH.md) 为准；本页只说明领域范围与入口。
