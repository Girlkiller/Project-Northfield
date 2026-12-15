# 长期路线图（ROADMAP）

> 版本：1.0.0 ｜ 建立日期：2026-12-15 ｜ 对应 [SYLLABUS.md](SYLLABUS.md) 与 [MILESTONES.md](MILESTONES.md)
>
> 本路线是**弹性学习日计划**，不是固定自然日期课表。默认每个学习日 60 分钟；7 个学习日为 1 周，30 个学习日为 1 个“学习月”（M01～M36 是学习月编号，不是日历月）。工作、家庭或理解难度导致中断时，不跳号、不虚报完成，按实际进度继续或插入补强日。

## 1. 设计原则

1. **先建立底层心智模型，再向上生长**：数据表示 → 数字逻辑 → CPU/内存 → 操作系统/网络 → 算法/语言/编译 → 数据库/分布式 → AI/大模型/Agent。
2. **从零实现核心机制**：每个阶段都有 Mini 项目和可验证成果；项目的目标是理解机制，不是复刻商业产品。
3. **知识依赖优先于进度**：诊断发现前置缺口时先补课；阶段门未通过不强行进入下一阶段。
4. **数学、安全、测试、工程实践、技术英语贯穿始终**：不把数学或工程素养完全推迟到后期。
5. **证据驱动掌握等级**：L0～L4 必须有独立回答、推导、代码、实验、变式或系统设计证据；生成课程不等于学会。
6. **24 个月为核心期，25～36 个月为专家深化期**：最早 24 个月完成核心阶段只表示“具备广泛扎实基础与独立研究起点”，不表示在所有领域达到顶尖专家水平。

## 2. 阶段总览

| 阶段 | 学习月 | 主题 | 核心成果（进入下一阶段的关键证据） |
| --- | --- | --- | --- |
| 阶段一：计算机底层基础 | M01～M03 | 数据表示、数字逻辑、CPU、汇编、内存、操作系统、计算机网络 | 理解程序从源码到执行的完整过程；Mini CPU、Mini Assembler、Mini Memory Allocator、Mini Shell/File System、基础 OS 实验与网络分析报告 |
| 阶段二：算法与程序运行机制 | M04～M06 | 数据结构、算法、并发、编译原理、编程语言、Runtime、网络编程 | 独立实现核心数据结构；Mini VM、Mini Interpreter、Mini Thread Pool、Mini HTTP Server；Mini Compiler 为进阶项目 |
| 阶段三：数据库与后端系统 | M07～M10 | 存储引擎、索引、事务、查询、缓存、消息队列、后端架构 | Mini Storage Engine、Mini Redis、Mini Database、Mini SQL Engine、Mini Message Queue 与后端综合项目 |
| 阶段四：软件架构与分布式系统 | M11～M15 | 软件设计、架构、高并发、分布式一致性、共识、云原生、大规模系统设计 | Mini Raft、Distributed KV Store、Mini API Gateway、负载均衡/任务调度、多个大规模系统设计档案 |
| 阶段五：人工智能基础 | M16～M19 | AI 数学、机器学习、神经网络、自动微分、Attention、Transformer | 数学推导笔记、经典 ML 实验、Mini Neural Network、Mini Autograd、Mini Optimizer、Mini Transformer 训练证据 |
| 阶段六：大模型与 AI 工程 | M20～M24 | LLM、训练与对齐、推理与部署、RAG、Agent、MCP、AI 基础设施 | Mini Tokenizer、Mini GPT、Mini Inference Engine、Mini Vector Database、Mini RAG、Mini Agent、Mini MCP Server、Mini Coding Agent |
| 阶段七：专家级深化 | M25～M36 | 研究方法、源码研究、专业方向深化、综合研究与开源贡献 | 技术报告、源码分析、独立研究/开源贡献、综合系统与下一阶段成长计划 |

## 3. 前 24 个学习月：月度路线

> 项目详情与状态见 [projects/INDEX.md](../projects/INDEX.md)。表中项目均为计划，除已明确标为进行者外尚未启动。

| 学习月 | 主题 | 核心内容 | 阶段成果 / 实践项目 |
| --- | --- | --- | --- |
| M01 | 数据表示与 CPU 基础 | 系统全景、二进制/十六进制、补码、溢出、IEEE 754、位运算、布尔代数、逻辑门、组合/时序逻辑、寄存器、内存/地址/字节序/指针/内存布局/栈堆、CPU/ALU/PC/ISA、汇编、指令周期、函数调用/调用栈、Cache | **Mini CPU**；Day 030 月度综合考核 |
| M02 | 汇编、内存与操作系统 | 汇编与调用约定巩固；OS 设计与用户/内核态、系统调用、进程/线程、上下文切换、调度、IPC、信号、同步、死锁、虚拟内存/页表/TLB/缺页、内存分配器、文件系统、I/O、驱动、Linux 内核与 XNU 初识、容器底层；C 内存管理实验 | Mini Assembler、Mini Memory Allocator、Mini Shell、Mini File System、基础 Mini OS 实验 |
| M03 | 操作系统深化与计算机网络 | Linux/XNU 源码片段阅读、基础 OS 实验收尾；OSI/TCP/IP、Ethernet、ARP、IPv4/IPv6、路由、NAT、DNS、UDP、TCP 流量/拥塞控制、HTTP、HTTP/2、HTTP/3、QUIC、TLS、HTTPS、WebSocket、代理、CDN、抓包、网络性能与安全 | 基础 OS 实验交付；Mini TCP/IP Lab；抓包与网络性能分析报告；组建 Mini HTTP Server 的前置知识 |
| M04 | 数据结构 | 数组、链表、栈、队列、哈希表/哈希算法、BST、AVL、红黑树、B+Tree、Trie、Skip List、Heap、Graph、Bloom Filter、Union-Find、概率型与并发数据结构；C/Swift/Python 实现差异 | Data Structure Library、Mini HashMap；独立实现与测试报告 |
| M05 | 算法与计算理论 | 时间/空间复杂度、排序、搜索、递归、分治、贪心、动态规划、回溯、图算法、字符串算法；自动机、可计算性、P/NP/NP-Complete；数学贯穿（离散、组合、概率） | Algorithm Library、复杂度与正确性证明、理论练习 |
| M06 | 编程语言、编译原理与网络编程 | 类型系统、泛型、多态、函数式、闭包、内存管理（ARC/GC/ownership/borrowing）、ABI/调用约定、Runtime、Swift Runtime/SwiftUI 机制；词法/语法/AST/语义/IR/SSA/优化/代码生成/链接装载/解释器/VM/JIT/AOT/LLVM；并发线程与线程池、网络编程 | **Mini VM、Mini Interpreter、Mini Thread Pool、Mini HTTP Server**；Mini Compiler（进阶，允许延伸至 M07 前） |
| M07 | 存储引擎与缓存 | Page、Buffer Pool、Heap File、B+Tree、LSM-Tree、WAL、压缩、恢复；Redis 核心数据结构与持久化；SQLite/RocksDB 源码片段 | Mini Storage Engine、Mini Redis |
| M08 | 数据库与事务 | 关系模型、SQL、ACID、隔离级别、MVCC、锁、日志与恢复、分布式数据库概览、向量数据库概览、PostgreSQL/SQLite/MySQL 对比 | Mini Database（事务与恢复可验证） |
| M09 | SQL 引擎、索引与消息队列 | 查询解析、查询优化、查询执行、Join 算法、索引、执行计划；缓存、消息队列、投递语义、幂等与重试；CMU 15-445 风格实验 | Mini SQL Engine、Mini Message Queue |
| M10 | 后端架构与工程化 | API 设计、认证与授权、单元/集成/性能/属性测试、模块化单体与微服务取舍、事件驱动、配置与部署、可观测性基础、后端安全 | 后端综合项目（整合数据库、缓存、消息队列与 API）；Mini Search Engine（选做） |
| M11 | 软件工程与软件架构 | SOLID、DRY、KISS、YAGNI、模块化、抽象、封装、耦合/内聚、设计模式、API 设计、TDD、重构、技术债务；分层、Clean、Hexagonal、Onion、MVC/MVVM/Redux/TCA、DDD、事件驱动、CQRS、Event Sourcing、模块化单体/微服务、插件与可扩展架构、架构评估 | 对已有项目做架构重构与 ADR/评估报告；架构考核 |
| M12 | 分布式基础与高可用 | 分布式模型、Lamport/Vector Clock、CAP/BASE、一致性模型、复制、分片、分布式锁、Leader Election、服务发现、API Gateway、负载均衡、幂等、重试、缓存一致性、高可用、容灾、多区域部署 | Mini Distributed Lock、Mini Load Balancer；故障注入报告 |
| M13 | 共识与分布式事务 | Raft、Paxos、Gossip、2PC、3PC、Saga、复制状态机、日志复制、成员变更、网络分区 | **Mini Raft、Distributed KV Store**（线性一致性/分区实验） |
| M14 | 高性能、云原生与可观测性 | 并发、异步 I/O、Reactor/Proactor、Event Loop、零拷贝、epoll/kqueue/io_uring、内存池/对象池、Lock-Free、Benchmark/Profiling、Docker、Kubernetes、云计算、CI/CD、DevOps、Logging/Metrics/Tracing、SRE、容量规划 | Mini API Gateway、Mini Task Scheduler、性能优化案例；容器化部署与可观测性演示 |
| M15 | 大规模系统设计工作坊 | 即时通讯、社交 Feed、搜索、文件存储、视频服务、电商、支付、秒杀、多租户、游戏服务器/万人在线、实时协作、高并发 API 平台、分布式任务调度 | 每个案例的设计文档、容量估算、故障演练与权衡答辩；综合系统设计档案 |
| M16 | AI 数学基础 | 向量、矩阵、张量、矩阵乘法、特征值/特征向量、导数/偏导/梯度/链式法则、概率分布、最大似然、信息熵、交叉熵、KL 散度、数值稳定性、优化理论 | 从零推导与 NumPy 实验笔记；Mini Transformer 的数学前置 |
| M17 | 机器学习 | 监督/无监督/强化学习基础、线性/逻辑回归、决策树/随机森林、SVM、聚类、PCA、特征工程、模型评估、过拟合、正则化、梯度下降、损失函数 | 经典 ML 从零实验与评估报告 |
| M18 | 深度学习与自动微分 | 感知机、神经网络、激活函数、前向/反向传播、自动微分、CNN、RNN、LSTM、Normalization、Residual、Optimizer、PyTorch 底层机制 | **Mini Neural Network、Mini Autograd、Mini Optimizer** |
| M19 | Attention 与 Transformer | 从向量相似度推导 Attention、Self-Attention、Multi-Head、位置编码、Transformer Encoder/Decoder、训练稳定性 | **Mini Transformer**（可训练小任务并解释梯度流） |
| M20 | 大语言模型基础与分词 | Tokenizer、BPE、Embedding、Positional Encoding、RoPE、Transformer Decoder、GPT、MoE、预训练与数据 | **Mini Tokenizer、Mini GPT（基础版）** |
| M21 | 大模型训练、微调与对齐 | 预训练流程、指令微调 SFT、LoRA、QLoRA、RLHF、DPO、GPU 并行与 CUDA 基础、分布式训练、训练/模型评估 | 小规模 GPT 训练与参数高效微调实验；评估报告（不追求商业规模） |
| M22 | 推理、部署与推理引擎 | 模型推理、Sampling、KV Cache、Flash Attention、Quantization、Speculative Decoding、GPU 并行计算、模型部署、推理引擎 | **Mini Inference Engine**（KV Cache、采样与量化对比） |
| M23 | 检索增强与向量数据库 | Prompt Engineering、Context Engineering、Structured Output、Function/Tool Calling、Embedding 检索、RAG、Hybrid Search、Reranking、Graph RAG、向量数据库、模型评估、AI 安全基础 | **Mini Vector Database、Mini RAG**；RAG/Agent 评估集 |
| M24 | Agent、MCP 与 AI 系统 | Agent Memory、Planning、Reasoning、Workflow、Multi-Agent、MCP、Agent Harness、Coding Agent、AI 自动化、Agent 评估、Prompt Injection 防护、权限隔离、Sandbox、AI 基础设施与产品架构 | **Mini Agent、Mini MCP Server、Mini Multi-Agent System、Mini Coding Agent**；综合 AI 系统 |

## 4. 阶段七：M25～M36 专家深化（弹性模板）

阶段七不预设所有人必须成为所有领域的顶尖专家。前 24 个月建立广泛扎实基础后，依据能力证据、兴趣与职业方向选择 **1 个主攻方向 + 1 个交叉方向**。下列安排是默认模板，可在 [CURRICULUM_CHANGELOG.md](CURRICULUM_CHANGELOG.md) 记录调整。

| 学习月 | 主题 | 目标与证据 |
| --- | --- | --- |
| M25～M26 | 研究方法与高级基础 | 论文阅读与复现方法、实验设计、性能/正确性分析、技术写作、英文文献阅读；补足方向所需高级数学或系统理论；产出 2 篇论文精读报告与 1 个可复现实验 |
| M27～M32 | 主攻方向深化 | 从候选方向选择：操作系统内核（Linux/XNU）、编译器与语言 Runtime（LLVM/Swift/CPython）、数据库内核（PostgreSQL/SQLite/RocksDB）、分布式系统（etcd/Raft/Kubernetes）、高性能计算、AI 推理引擎、LLM 训练、AI Agent/Coding Agent；每 1～2 月完成一个可验证的小型源码研究或原型里程碑 |
| M33～M34 | 交叉方向与综合研究 | 将交叉方向融入主攻问题，形成独立研究问题、原型、基准、对照实验与失败分析；形成 Technical Report |
| M35 | 开源贡献或复现研究 | 向相关开源项目提交可审查的 issue/PR/文档/测试/修复，或完成一篇高质量复现研究报告；记录版本/Commit 与真实结果 |
| M36 | 综合答辩与下一阶段规划 | 展示作品集、源码研究报告、性能与正确性证据；复盘 36 个月能力矩阵；制定下一阶段 12 个月成长计划；不自动“封顶”，持续终身学习 |

## 5. 晋升、补强与毕业标准

- **进入下一学习日**：当日核心目标有独立证据，必要考核通过；未通过则状态记 `NEEDS_REVIEW` / `IN_PROGRESS`，安排补强而非赶进度。
- **通过阶段门**：见 [MILESTONES.md](MILESTONES.md)。必须同时具备：概念解释、独立实现/实验、变式迁移、源码或设计分析、错题与薄弱点已处理。具体分数不是唯一标准。
- **24 个月核心期毕业的最低画像**：能解释并实验验证程序从源码到执行的关键层次；独立实现多个核心 Mini 系统；阅读并分析过真实开源项目的最小模块；完成一定规模系统设计与权衡论证；理解现代 AI 从数学、训练到推理与 Agent 工程的主干；具备自主提出并研究新问题的习惯。
- **弹性调整**：某月未完成时顺延学习日或拆分课程；因工作/兴趣调整顺序时保持知识依赖完整，不篡改历史记录。课程调整记录在 [CURRICULUM_CHANGELOG.md](CURRICULUM_CHANGELOG.md)。
