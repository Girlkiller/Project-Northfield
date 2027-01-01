# 知识库索引（KNOWLEDGE INDEX）

> 最近更新：2027-01-01（`CS-ARCH-001` 逾期间隔复习补正后完成，非独立通过；Day 002 学习进行中）｜ 已准备知识点文件：3｜ 已有评估证据的知识点：1
>
> 知识库负责**长期知识沉淀**：稳定编号、核心定义、底层原理、常见误区、关联课程/实验/项目/资料、掌握等级与复习时间。每日课程负责教学过程，状态文件负责运行时恢复；不要在三处重复维护大段相同内容。

## 1. 使用方式与生命周期

- **编号格式**：`领域前缀-子领域-三位序号`，全局唯一、不复用。例如 `CS-BIN-001`、`CS-CPU-010`、`OS-VM-001`、`DIST-RAFT-001`、`LANG-RT-001`、`COMP-AST-001`、`DB-INDEX-001`、`AI-ATTN-001`、`AGENT-MCP-001`。
- **文件命名**：`knowledge/<domain>/<ID>-<kebab-case-english>.md`，例如 `CS-ARCH-001-computer-system-overview.md`。完整模板见 [KNOWLEDGE_POINT.md](../templates/KNOWLEDGE_POINT.md)。
- **建立时机**：对应学习日正式准备时建立文件（初始 `mastery: L0`、`masteryEvidence: none`，表示尚未学习/无证据）；之后的等级与复习日期只能依据真实考核与复习更新，不因课程生成自动提升。
- **状态字段**：frontmatter 中 `status` 可取 `prepared`（课程已准备）、`learning`（学习进行中）、`review`（待/在复习）、`stable`（有持续证据的稳定掌握）；`mastery` 取 `L0`～`L4`。正文中保留可读的掌握等级与证据记录，不虚构历史。
- **依赖关系**：全局依赖与 M01 知识地图以 [KNOWLEDGE_GRAPH.md](../curriculum/KNOWLEDGE_GRAPH.md) 为准；知识文件记录自己的前置与后续使用，不复制整张图。
- **工具校验**：`python3 tools/northfield.py check` 会扫描 `knowledge/**/*.md` frontmatter 中的 `id` 并检测重复；创建新知识文件后运行检查。

## 2. 领域前缀与入口

| 领域目录 | 前缀 | 范围概要 | 当前已准备知识点 |
| --- | --- | --- | --- |
| [mathematics/](mathematics/README.md) | `MATH` | 离散、逻辑、图论、组合、数论、线代、微积分、概率统计、信息论、数值计算 | 0 |
| [computation-theory/](computation-theory/README.md) | `CT` | 自动机、可计算性、复杂度、P/NP/NP-Complete | 0 |
| [computer-architecture/](computer-architecture/README.md) | `CS` | 数据表示、数字逻辑、CPU、ISA、汇编、内存与存储层次 | 3（`CS-ARCH-001`、`CS-BIN-001`、`CS-BIN-002`） |
| [operating-systems/](operating-systems/README.md) | `OS` | 进程/线程、调度、虚拟内存、文件系统、I/O、IPC、内核 | 0 |
| [data-structures/](data-structures/README.md) | `DS` | 线性结构、哈希、树、堆、图、概率型与并发数据结构 | 0 |
| [algorithms/](algorithms/README.md) | `ALG` | 复杂度、排序搜索、分治/贪心/DP/回溯、图与字符串算法 | 0 |
| [programming-languages/](programming-languages/README.md) | `LANG` | 类型系统、泛型/多态、函数式、闭包、内存管理、ABI、Runtime | 0 |
| [compilers/](compilers/README.md) | `COMP` | 词法/语法/AST/语义、IR/SSA、优化、代码生成、链接装载、VM/JIT | 0 |
| [computer-networks/](computer-networks/README.md) | `NET` | OSI/TCP/IP、路由、DNS、TCP/UDP、HTTP、QUIC、TLS、Socket | 0 |
| [concurrency/](concurrency/README.md) | `CONC` | 锁、原子操作、内存模型、异步 I/O、线程池、Event Loop、无锁 | 0 |
| [databases/](databases/README.md) | `DB` | 存储引擎、索引、事务、MVCC、WAL、查询优化与执行、缓存/队列 | 0 |
| [distributed-systems/](distributed-systems/README.md) | `DIST` | 时钟、CAP/BASE、一致性、复制、分片、Raft、分布式事务 | 0 |
| [software-architecture/](software-architecture/README.md) | `SWA` | 软件工程原则、测试、重构、架构风格、DDD、事件驱动、系统设计 | 0 |
| [security/](security/README.md) | `SEC` | 内存安全、输入验证、认证授权、密码学基础、最小权限、沙箱 | 0 |
| [performance/](performance/README.md) | `PERF` | Benchmark、Profiling、局部性、并发性能、异步 I/O、容量规划 | 0 |
| [machine-learning/](machine-learning/README.md) | `ML` | 监督/无监督/强化基础、经典模型、评估、过拟合、梯度下降 | 0 |
| [deep-learning/](deep-learning/README.md) | `DL` | 神经网络、反向传播、自动微分、CNN/RNN、优化器、PyTorch 机制 | 0 |
| [large-language-models/](large-language-models/README.md) | `LLM` | Tokenizer、Transformer、GPT、训练/微调/对齐、推理与量化 | 0 |
| [ai-agents/](ai-agents/README.md) | `AGENT` | RAG、Agent、MCP、多 Agent、Harness、Coding Agent、安全与评估 | 0 |

> 命名消歧：`DS-` 专用于数据结构（Data Structures）；分布式系统统一用 `DIST-`（如 `DIST-RAFT-001`），避免与数据结构前缀冲突。`CS-` 在本书中指计算机组成/体系结构（Computer Systems/Architecture），即使该词在其他语境也可泛指计算机科学。

## 3. 当前知识点清单

| 知识编号 | 中文名称 | 领域 | 首次课程 | 掌握等级 | 最近复习 | 下次复习 | 文件 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `CS-ARCH-001` | 计算机系统全景 | computer-architecture | [Day 001](../daily/month-01/day-001/README.md)（`COMPLETED`） | L2（首次巩固期） | 2027-01-01 | 2027-01-02 | [查看](computer-architecture/CS-ARCH-001-computer-system-overview.md) |
| `CS-BIN-001` | 二进制与十六进制 | computer-architecture | [Day 002](../daily/month-01/day-002/README.md)（`IN_PROGRESS`） | L0（尚未学习 / 无证据） | — | — | [查看](computer-architecture/CS-BIN-001-binary-and-hexadecimal.md) |
| `CS-BIN-002` | 位、字节与数据表示 | computer-architecture | [Day 002](../daily/month-01/day-002/README.md)（`IN_PROGRESS`） | L0（尚未学习 / 无证据） | — | — | [查看](computer-architecture/CS-BIN-002-bits-bytes-data-representation.md) |

> M01 的其余知识点已在 [知识依赖图](../curriculum/KNOWLEDGE_GRAPH.md) 登记编号与依赖，但对应学习日尚未准备，故此处不提前列出知识文件。其他 18 个领域的入口页当前仅提供范围与编号约定，待对应学习日准备后按真实进度填充。

## 4. 知识点文件必备内容

每个知识文件包含：知识编号、中文名称、英文名称、所属领域、前置知识、核心定义、底层原理、实际应用、常见误区、相关课程、实验链接、实践项目、参考资料、掌握等级、最近复习时间、下次复习时间；以及按日期追加的“掌握证据与复习记录”。模板：[templates/KNOWLEDGE_POINT.md](../templates/KNOWLEDGE_POINT.md)。
