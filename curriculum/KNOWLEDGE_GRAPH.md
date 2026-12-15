# 知识依赖图（KNOWLEDGE GRAPH）

> 版本：1.0.0 ｜ 建立日期：2026-12-15
>
> 本文件回答五个问题：**学某知识前需要什么？它会被哪些后续内容使用？当前缺少哪些前置？哪些已掌握？哪些需要复习？**
> 图中边表示“先学 → 后学”的直接依赖；动态掌握等级不在此重复维护，以 [知识库索引](../knowledge/INDEX.md)、[技能矩阵](../profile/SKILL_MATRIX.md) 与 [复习队列](../profile/REVIEW_QUEUE.md) 为准。

## 1. 编号与状态约定

- 知识点编号：`领域前缀-子领域-三位序号`，全局唯一，不复用。完整领域前缀见 [知识库索引](../knowledge/INDEX.md)。
- 掌握等级：`L0` 未学习/无证据、`L1` 知道概念、`L2` 理解原理、`L3` 独立应用、`L4` 深入掌握。等级只能由实际证据提升。
- 已建立知识库文件的知识点：截至初始化仅 `CS-ARCH-001`；其余 M01 知识点已在下图登记编号与依赖，将在对应学习日正式准备时创建知识文件（初始 L0 / 未评估），不提前批量创建空壳。
- 查询方式：
  - **学之前缺什么**：在下方 M01 表 “直接前置” 列或图中沿箭头反向查找，直到已掌握节点。
  - **后续哪里会用到**：查 “后续用于” 列或沿箭头正向查找。
  - **是否掌握**：查知识文件/技能矩阵的等级与证据；无证据一律按未掌握处理。
  - **何时复习**：查 [复习队列](../profile/REVIEW_QUEUE.md)；到期任务由 `python3 tools/northfield.py review` 提示。

## 2. 阶段级依赖总览

```mermaid
flowchart LR
    P1["阶段一 M01-M03<br/>底层基础：组成/OS/网络"]
    P2["阶段二 M04-M06<br/>算法/语言/编译/并发/网络编程"]
    P3["阶段三 M07-M10<br/>数据库与后端系统"]
    P4["阶段四 M11-M15<br/>架构/分布式/高性能/系统设计"]
    P5["阶段五 M16-M19<br/>AI 数学/ML/深度学习/Transformer"]
    P6["阶段六 M20-M24<br/>LLM/训练推理/RAG/Agent"]
    P7["阶段七 M25-M36<br/>研究方法与专家深化"]
    T["贯穿线：数学 · 技术英语 · 安全 · 测试 · 工程实践"]

    P1 --> P2
    P2 --> P3
    P3 --> P4
    P1 -. "内存、并发与网络基础" .-> P4
    P2 -. "复杂度、Runtime 与系统思维" .-> P5
    P4 -. "分布式、存储与系统工程" .-> P6
    P5 --> P6
    P6 --> P7
    P4 --> P7
    P5 --> P7
    T -.-> P1
    T -.-> P2
    T -.-> P3
    T -.-> P4
    T -.-> P5
    T -.-> P6
    T -.-> P7
```

**跨阶段关键依赖说明**

- 阶段二的数据结构/算法依赖阶段一的“内存、地址、指针、复杂度直觉”；编译与 Runtime 依赖“ISA、汇编、调用约定、内存布局”。
- 阶段三的存储引擎依赖“文件系统、I/O、B+Tree、并发控制”；查询引擎依赖“算法、数据结构、编译器前端概念”。
- 阶段四的共识与高并发依赖“线程、锁、原子操作、内存模型、网络协议、操作系统调度”。
- 阶段五的自动微分依赖“微积分链式法则、线性代数、Python 编程”；Transformer 依赖“矩阵乘法、Attention、反向传播、优化器”。
- 阶段六的推理引擎依赖“Transformer、内存层次、并行计算、系统工程”；RAG/Agent 依赖“后端、数据库、检索、分布式、安全与评估”。
- 阶段七没有固定新课表，围绕选定方向沿上述依赖向上游回溯补足高级理论。

## 3. M01 知识依赖图（Day 001～030）

```mermaid
flowchart TD
    subgraph REP["数据表示"]
        CS_ARCH_001["CS-ARCH-001<br/>计算机系统全景"]
        CS_BIN_001["CS-BIN-001<br/>二进制与十六进制"]
        CS_BIN_002["CS-BIN-002<br/>位、字节与数据表示"]
        CS_BIN_003["CS-BIN-003<br/>有符号整数与补码"]
        CS_BIN_004["CS-BIN-004<br/>整数溢出"]
        CS_BIN_005["CS-BIN-005<br/>浮点数与 IEEE 754"]
        CS_BIN_006["CS-BIN-006<br/>位运算"]
    end
    subgraph LOGIC["数字逻辑"]
        CS_LOGIC_001["CS-LOGIC-001<br/>布尔代数"]
        CS_LOGIC_002["CS-LOGIC-002<br/>逻辑门"]
        CS_LOGIC_003["CS-LOGIC-003<br/>组合逻辑"]
        CS_LOGIC_004["CS-LOGIC-004<br/>加法器"]
        CS_LOGIC_005["CS-LOGIC-005<br/>时序逻辑"]
    end
    subgraph MEM["内存与程序布局"]
        CS_MEM_001["CS-MEM-001<br/>内存与地址"]
        CS_MEM_002["CS-MEM-002<br/>字节序"]
        LANG_PTR_001["LANG-PTR-001<br/>指针"]
        CS_MEM_003["CS-MEM-003<br/>内存布局"]
        CS_MEM_004["CS-MEM-004<br/>栈与堆"]
        CS_MEM_005["CS-MEM-005<br/>高速缓存 Cache"]
        CS_MEM_006["CS-MEM-006<br/>CPU 与内存交互"]
    end
    subgraph CPU["CPU 与程序执行"]
        CS_CPU_001["CS-CPU-001<br/>寄存器"]
        CS_CPU_002["CS-CPU-002<br/>CPU 基本组成"]
        CS_CPU_003["CS-CPU-003<br/>ALU"]
        CS_CPU_004["CS-CPU-004<br/>程序计数器"]
        CS_CPU_005["CS-CPU-005<br/>指令集架构"]
        CS_CPU_006["CS-CPU-006<br/>汇编语言"]
        CS_CPU_007["CS-CPU-007<br/>指令执行周期"]
        CS_CPU_008["CS-CPU-008<br/>函数调用"]
        CS_CPU_009["CS-CPU-009<br/>调用栈"]
        CS_CPU_010["CS-CPU-010<br/>Mini CPU 综合实验"]
    end

    CS_ARCH_001 --> CS_BIN_001
    CS_BIN_001 --> CS_BIN_002
    CS_BIN_002 --> CS_BIN_003
    CS_BIN_003 --> CS_BIN_004
    CS_BIN_002 --> CS_BIN_005
    CS_BIN_001 --> CS_BIN_006
    CS_BIN_003 --> CS_BIN_006
    CS_BIN_001 --> CS_LOGIC_001
    CS_LOGIC_001 --> CS_LOGIC_002
    CS_LOGIC_002 --> CS_LOGIC_003
    CS_LOGIC_003 --> CS_LOGIC_004
    CS_LOGIC_002 --> CS_LOGIC_005
    CS_LOGIC_005 --> CS_CPU_001
    CS_CPU_001 --> CS_MEM_001
    CS_BIN_002 --> CS_MEM_001
    CS_MEM_001 --> CS_MEM_002
    CS_BIN_002 --> CS_MEM_002
    CS_MEM_001 --> LANG_PTR_001
    CS_MEM_001 --> CS_MEM_003
    LANG_PTR_001 --> CS_MEM_003
    CS_MEM_003 --> CS_MEM_004
    LANG_PTR_001 --> CS_MEM_004
    CS_LOGIC_004 --> CS_CPU_002
    CS_LOGIC_005 --> CS_CPU_002
    CS_CPU_001 --> CS_CPU_002
    CS_MEM_001 --> CS_CPU_002
    CS_CPU_002 --> CS_CPU_003
    CS_LOGIC_004 --> CS_CPU_003
    CS_BIN_006 --> CS_CPU_003
    CS_CPU_002 --> CS_CPU_004
    CS_CPU_001 --> CS_CPU_004
    CS_CPU_002 --> CS_CPU_005
    CS_CPU_004 --> CS_CPU_005
    CS_MEM_001 --> CS_CPU_005
    CS_CPU_005 --> CS_CPU_006
    CS_CPU_002 --> CS_CPU_007
    CS_CPU_004 --> CS_CPU_007
    CS_CPU_005 --> CS_CPU_007
    CS_MEM_001 --> CS_CPU_007
    CS_CPU_006 --> CS_CPU_008
    CS_CPU_007 --> CS_CPU_008
    CS_CPU_004 --> CS_CPU_008
    CS_MEM_004 --> CS_CPU_008
    CS_CPU_008 --> CS_CPU_009
    CS_MEM_004 --> CS_CPU_009
    CS_MEM_001 --> CS_MEM_005
    CS_CPU_002 --> CS_MEM_005
    CS_CPU_007 --> CS_MEM_005
    CS_MEM_005 --> CS_MEM_006
    CS_CPU_007 --> CS_MEM_006
    CS_LOGIC_005 --> CS_CPU_010
    CS_CPU_003 --> CS_CPU_010
    CS_CPU_004 --> CS_CPU_010
    CS_CPU_005 --> CS_CPU_010
    CS_CPU_007 --> CS_CPU_010
    CS_MEM_001 --> CS_CPU_010
```

> 说明：图中不包含 Day 007 / 014 / 021 / 028 的周复盘与考核日，也不包含 Day 030 的月度验收；这些日子用于巩固、补强与证据采集，不引入新知识点编号。数学线提供集合、逻辑、进制与运算的直观基础，其形式化编号在数学线学习时补充。

## 4. M01 知识点索引与直接依赖

| 编号 | 中文名称 | 首次学习日 | 直接前置 | 后续用于（节选） |
| --- | --- | --- | --- | --- |
| `CS-ARCH-001` | 计算机系统全景 | [Day 001](../daily/month-01/day-001/README.md) | 无（只需基本终端操作） | 作为整个课程的问题地图；直接引出 `CS-BIN-001`、`CS-CPU-006` 的语境 |
| `CS-BIN-001` | 二进制与十六进制 | Day 002 | `CS-ARCH-001` | `CS-BIN-002`、`CS-BIN-006`、`CS-LOGIC-001` |
| `CS-BIN-002` | 位、字节与数据表示 | Day 002 | `CS-BIN-001` | `CS-BIN-003`、`CS-BIN-005`、`CS-MEM-001`、`CS-MEM-002` |
| `CS-BIN-003` | 有符号整数与补码 | Day 003 | `CS-BIN-002` | `CS-BIN-004`、`CS-BIN-006`、`CS-CPU-003`（减法）、溢出分析 |
| `CS-BIN-004` | 整数溢出 | Day 004 | `CS-BIN-003` | C 系统编程、安全漏洞与性能分析中的未定义行为诊断 |
| `CS-BIN-005` | 浮点数与 IEEE 754 | Day 005 | `CS-BIN-002` | 数值计算、机器学习、AI 数值稳定性 |
| `CS-BIN-006` | 位运算 | Day 006 | `CS-BIN-001`、`CS-BIN-003` | `CS-CPU-003`、协议字段解析、掩码与性能技巧 |
| `CS-LOGIC-001` | 布尔代数 | Day 008 | `CS-BIN-001`、基础逻辑直观 | `CS-LOGIC-002`、条件电路与化简 |
| `CS-LOGIC-002` | 逻辑门 | Day 009 | `CS-LOGIC-001` | `CS-LOGIC-003`、`CS-LOGIC-005` |
| `CS-LOGIC-003` | 组合逻辑 | Day 010 | `CS-LOGIC-002` | `CS-LOGIC-004`、译码/多路选择与 CPU 控制 |
| `CS-LOGIC-004` | 加法器 | Day 011 | `CS-LOGIC-003` | `CS-CPU-003`（ALU）、`CS-CPU-010` |
| `CS-LOGIC-005` | 时序逻辑 | Day 012 | `CS-LOGIC-002` | `CS-CPU-001`、`CS-CPU-002`、`CS-CPU-010` |
| `CS-CPU-001` | 寄存器 | Day 013 | `CS-LOGIC-005` | `CS-MEM-001`、`CS-CPU-002`、`CS-CPU-004` |
| `CS-MEM-001` | 内存与地址 | Day 015 | `CS-BIN-002`、`CS-CPU-001` | `CS-MEM-002`、`LANG-PTR-001`、`CS-MEM-003`、`CS-CPU-002/005/007`、`CS-MEM-005` |
| `CS-MEM-002` | 字节序 | Day 016 | `CS-MEM-001`、`CS-BIN-002` | 网络字节序、序列化、二进制文件与跨平台数据交换（M03/M06） |
| `LANG-PTR-001` | 指针 | Day 017 | `CS-MEM-001` | `CS-MEM-003`、`CS-MEM-004`、C 系统编程与 OS 项目 |
| `CS-MEM-003` | 内存布局 | Day 018 | `CS-MEM-001`、`LANG-PTR-001` | `CS-MEM-004`、链接与装载（M06）、调试与安全 |
| `CS-MEM-004` | 栈与堆 | Day 019 | `CS-MEM-003`、`LANG-PTR-001` | `CS-CPU-008`、`CS-CPU-009`、内存分配器（M02） |
| `CS-CPU-002` | CPU 基本组成 | Day 020 | `CS-LOGIC-004`、`CS-LOGIC-005`、`CS-CPU-001`、`CS-MEM-001` | `CS-CPU-003/004/005/007`、`CS-MEM-005` |
| `CS-CPU-003` | ALU | Day 020 | `CS-CPU-002`、`CS-LOGIC-004`、`CS-BIN-006` | `CS-CPU-010`、流水线与性能分析 |
| `CS-CPU-004` | 程序计数器 | Day 022 | `CS-CPU-002`、`CS-CPU-001` | `CS-CPU-005/007/008`、`CS-CPU-010` |
| `CS-CPU-005` | 指令集架构 | Day 022 | `CS-CPU-002`、`CS-CPU-004`、`CS-MEM-001` | `CS-CPU-006/007/010`、编译与链接（M06） |
| `CS-CPU-006` | 汇编语言 | Day 023 | `CS-CPU-005`、`CS-ARCH-001` | `CS-CPU-008`、`CS-CPU-010`、源码研究 |
| `CS-CPU-007` | 指令执行周期 | Day 024 | `CS-CPU-002/004/005`、`CS-MEM-001` | `CS-CPU-008`、`CS-MEM-005/006`、`CS-CPU-010`、流水线 |
| `CS-CPU-008` | 函数调用 | Day 025 | `CS-CPU-006/007/004`、`CS-MEM-004` | `CS-CPU-009`、调用约定/ABI、递归、栈帧分析 |
| `CS-CPU-009` | 调用栈 | Day 026 | `CS-CPU-008`、`CS-MEM-004` | 递归、栈溢出、调试器 Backtrace、Runtime（阶段二） |
| `CS-MEM-005` | 高速缓存 Cache | Day 027 | `CS-MEM-001`、`CS-CPU-002`、`CS-CPU-007` | `CS-MEM-006`、局部性优化、性能工程、GPU 内存层次 |
| `CS-MEM-006` | CPU 与内存交互 | Day 027 | `CS-MEM-005`、`CS-CPU-007` | 性能分析、Cache 一致性、多核与并发（阶段一/二/四） |
| `CS-CPU-010` | Mini CPU 综合实验 | Day 029～030 | `CS-LOGIC-005`、`CS-CPU-003/004/005/006/007`、`CS-MEM-001` | M01 阶段成果；后续 Mini VM / 编译 / 体系结构深化 |

## 5. 依赖缺口与复习判定规则

1. 学习新知识点前先检查其全部**直接前置**；任一前置为 `L0` 或证据可疑，则先补前置，不带着缺口硬推。
2. 复习优先级：后续课程马上依赖的知识 → 曾经答错的知识 → 掌握等级低的知识 → 长期未用的知识 → 核心基础知识。
3. 若学习者能解释却无法动手，最高只能为 `L2`；若能照步骤完成却无法解释原因，不高于 `L3`，并安排“为什么”与变式考核。
4. 掌握等级、最近复习与下次复习日期更新后，同步 [复习队列](../profile/REVIEW_QUEUE.md)、知识文件和 `CURRENT_STATE.json` 的缓存字段；不要让依赖图成为第二份动态状态表。
