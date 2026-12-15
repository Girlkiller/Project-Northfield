# 课程大纲（SYLLABUS）

> 版本：1.0.0 ｜ 建立日期：2026-12-15
>
> 本大纲给出所有核心知识领域的模块、主题与证据形式；月度安排与项目对应见 [ROADMAP.md](ROADMAP.md)、[MILESTONES.md](MILESTONES.md)，知识点依赖见 [KNOWLEDGE_GRAPH.md](KNOWLEDGE_GRAPH.md)。具体每日课程按实际进度逐日生成，不一次性生成未来数年详细课表。

## 0. 编号约定与贯穿线

- 阶段模块编号：`F`（阶段一 Foundations）、`A/L`（阶段二 Algorithms/Languages）、`D`（阶段三 Data）、`S`（阶段四 Systems/Architecture）、`AI`（阶段五 AI 基础）、`G`（阶段六 大模型与 AI 工程）、`R`（阶段七 Research）。
- 知识点编号规则：`领域前缀-子领域-三位序号`，例如 `CS-BIN-001`、`CS-CPU-010`、`OS-VM-001`、`DIST-RAFT-001`、`AGENT-MCP-001`。完整前缀表见 [知识库索引](../knowledge/INDEX.md)。知识点编号全局唯一、不复用；出现在每日课程与知识库中。
- **贯穿线（不在后期才补）**：
  - `T-MATH` 数学基础：离散/集合/逻辑/图/组合/数论；线性代数、微积分、概率统计、信息论按 AI 与算法需要逐步加深。
  - `T-ENG` 技术英语：每日核心术语卡、英文官方文档节选、RFC/源码注释/论文阅读，逐步过渡到英文技术说明写作。
  - `T-SEC` 安全意识：边界检查、未定义行为、内存安全、输入验证、最小权限、密钥管理、Prompt Injection 与沙箱。
  - `T-TEST` 测试与验证：单元/集成/属性/性能测试、断言、不变量、故障注入、可复现实验。
  - `T-ENGINEER` 工程实践：Git、调试、Profiling、文档、代码审查、重构、技术决策与权衡记录。

## 1. 阶段一：计算机底层基础（M01～M03）

| 模块 | 核心主题 | 实践与证据 |
| --- | --- | --- |
| F01 计算机系统全景与工具链 | 计算机系统五大部分、存储程序思想、抽象层次、源码→可执行文件→进程、编译器/汇编器/链接器/加载器/OS 分工、延迟数量级、终端与 Git 基础 | Day 001 诊断与源码旅程实验；能用自己的话完整解释一行 C 代码如何变成输出 |
| F02 数据表示与位运算 | 二进制/十六进制、位与字节、无符号/有符号整数、补码、符号扩展、整数溢出与 C 未定义行为、IEEE 754 浮点（规格化/次正规/特殊值/舍入/精度）、字节序、位运算（掩码/置位/清位/翻转/移位） | 手工转换与推导；C 程序观察位模式；溢出与浮点误差实验；错误分析 |
| F03 布尔代数与数字逻辑 | 布尔代数公理、真值表、De Morgan、SOP/POS、化简；AND/OR/NOT/NAND/NOR/XOR/XNOR、通用门；组合逻辑（编码器/译码器/多路选择器/比较器）；半加器/全加器/行波进位/先行进位；锁存器/触发器/时钟/建立保持/有限状态机 | 真值表与门级设计；4 位加法器；D 触发器与寄存器设计；周考核变式题 |
| F04 CPU、汇编与存储层次 | 内存与地址空间、指针、C 内存布局、栈与堆、生命周期；CPU 组成（datapath/control）、ALU 与标志位、PC、IR、ISA、RISC/CISC、ARM/x86/RISC-V 比较、汇编语言、指令周期、单周期/多周期/流水线、冒险、分支预测、乱序执行、SIMD、函数调用约定与调用栈、Cache 映射/局部性/命中率/写策略、Cache 一致性、总线、中断、DMA、GPU 基础 | **Mini CPU**（取指-译码-执行、测试程序、Trace、答辩）；汇编阅读与手写小程序；调用栈与 Cache 地址划分练习；阶段门考核 |
| F05 操作系统 | OS 设计原理、用户态/内核态、系统调用、进程/线程、上下文切换、CPU 调度、虚拟内存、页表、TLB、缺页异常、内存分配、文件系统、I/O、设备驱动、IPC、信号、Socket、锁、信号量、死锁、原子操作、内存屏障、内存模型、Linux 内核、Darwin/XNU、容器底层 | Mini Assembler、Mini Memory Allocator、Mini Shell、Mini File System、基础 OS 实验；系统调用/内存/调度观察报告 |
| F06 计算机网络 | OSI 与 TCP/IP、Ethernet、ARP、IPv4/IPv6、路由、NAT、DNS、UDP、TCP（连接、可靠性、流量控制、拥塞控制）、HTTP、HTTP/2、HTTP/3、QUIC、TLS、HTTPS、WebSocket、Socket 编程、网络代理、CDN、网络抓包、网络性能分析、网络安全 | Mini TCP/IP Lab；抓包分析与 HTTP/TLS 观察；网络性能测量；为 Mini HTTP Server 打基础 |

## 2. 阶段二：算法与程序运行机制（M04～M06）

| 模块 | 核心主题 | 实践与证据 |
| --- | --- | --- |
| A01 数据结构 | 数组、链表、栈、队列、哈希表与哈希算法、BST、AVL Tree、Red-Black Tree、B-Tree、B+Tree、Trie、Skip List、Heap、Graph、Bloom Filter、Union-Find、概率型数据结构、并发数据结构；复杂度与均摊分析；Swift/Java/Python 等实现差异 | Data Structure Library、Mini HashMap；独立实现 + 单元/属性测试 + 复杂度分析报告 |
| A02 算法设计 | 排序、搜索、递归、分治、贪心、动态规划、回溯、图算法（遍历、最短路、最小生成树、拓扑）、字符串算法、随机化/近似思想、时间/空间复杂度、正确性证明与不变量 | Algorithm Library；每类算法的手工推导、独立实现、Benchmark、错误分支复盘 |
| A03 计算理论 | 有限自动机、正则语言、上下文无关文法、图灵机、可计算性与不可判定性、计算复杂度、P/NP/NP-Complete、归约、近似算法边界 | 手工推导与归约练习；能解释“为什么有些问题可能无法高效求解”及其工程含义 |
| L01 编程语言与 Runtime | 编程语言设计、类型系统、泛型、多态、函数式编程、闭包、内存管理、ARC、Garbage Collection、Ownership、Borrowing、Runtime、ABI、Calling Convention、Swift Runtime、SwiftUI 底层机制 | 小型语言特性实验；手写 GC 标记-清除/Mini Runtime；阅读 Swift/CPython 最小源码片段；比较 ARC/GC/Ownership 权衡 |
| L02 编译原理 | 词法分析、语法分析、AST、语义分析、IR、SSA、编译优化、代码生成、汇编、链接、装载、解释器、虚拟机、JIT、AOT、LLVM | Mini Interpreter、Mini VM、Mini Compiler（词法→语法→AST→IR→字节码/汇编）；测试程序集与错误诊断 |
| L03 并发与系统编程 | 线程、锁、条件变量、信号量、原子操作、内存模型、内存屏障、死锁、无锁基础、线程池、Event Loop、异步任务、调度与取消、并发正确性测试 | Mini Thread Pool；竞态复现与修复、死锁分析、压力测试与性能对比 |
| L04 网络编程 | Socket API、阻塞/非阻塞 I/O、I/O 多路复用（kqueue/epoll 基础）、Reactor/Proactor 初识、HTTP 请求解析、连接管理、超时、零拷贝概念 | **Mini HTTP Server**（静态文件/简单路由、并发连接、测试与压测）；与 F06 协议知识互相验证 |

## 3. 阶段三：数据库与后端系统（M07～M10）

| 模块 | 核心主题 | 实践与证据 |
| --- | --- | --- |
| D01 存储引擎与索引 | 数据库存储结构、Page、Buffer Pool、Heap File、B+Tree、LSM-Tree、WAL、数据压缩、数据恢复；SQLite、RocksDB 架构比较与源码片段 | Mini Storage Engine；崩溃恢复/随机读写性能实验；B+Tree 与 LSM 权衡报告 |
| D02 数据库与事务 | 关系模型与 SQL、ACID、事务隔离级别、MVCC、锁机制、日志与恢复、PostgreSQL/SQLite/MySQL 对比、分布式数据库与向量数据库基础 | Mini Database；并发事务隔离实验、故障恢复测试；隔离级别异常复现（脏读/不可重复读/幻读等） |
| D03 查询解析、优化与执行 | 查询解析、查询优化（规则/代价基础）、查询执行、Join 算法（嵌套循环/哈希/排序合并）、索引选择、执行计划 | **Mini SQL Engine**；解析 SQL→执行计划→执行；EXPLAIN 分析与 Join 性能对比 |
| D04 缓存与消息队列 | 缓存模型与失效、Redis 数据结构/持久化/过期/淘汰、消息队列、投递语义、幂等、重试、死信、顺序与分区基础 | Mini Redis、Mini Message Queue；持久化/重启/重复投递测试；一致性取舍说明 |
| D05 后端架构与工程 | API 设计、认证授权基础、模块化单体、微服务边界、事件驱动、配置与部署、可观测性基础、后端安全、单元/集成/性能测试 | 后端综合项目（API + 数据库 + 缓存 + 队列 + 测试 + 文档）；架构与威胁模型评审 |

## 4. 阶段四：软件架构与分布式系统（M11～M15）

| 模块 | 核心主题 | 实践与证据 |
| --- | --- | --- |
| S01 软件工程 | 软件设计原则、SOLID、DRY、KISS、YAGNI、模块化、抽象、封装、耦合与内聚、设计模式、API 设计、测试驱动开发、单元测试、集成测试、性能测试、属性测试、软件重构、技术债务管理、代码审查 | 对已有 Mini 项目做测试补齐、重构与技术债务报告；代码审查记录；可复现 Benchmark |
| S02 软件架构 | 分层架构、Clean Architecture、Hexagonal Architecture、Onion Architecture、MVC、MVVM、Redux、TCA、领域驱动设计、Event-Driven Architecture、CQRS、Event Sourcing、Modular Monolith、Microservices、插件架构、可扩展架构、系统架构评估 | 架构评估报告与 ADR；对既有项目两种架构方案对比；架构答辩 |
| S03 分布式系统基础 | 分布式基本模型、时钟与逻辑时钟、Lamport Clock、Vector Clock、CAP、BASE、一致性模型、复制、分片、分布式锁、Leader Election、服务发现、API Gateway、负载均衡、幂等、重试、缓存一致性、高可用、容灾、多区域部署 | Mini Distributed Lock、Mini Load Balancer；网络分区/时钟偏移/故障注入实验与正确性分析 |
| S04 共识与分布式事务 | Raft、Paxos 基础、Gossip、分布式事务、2PC、3PC、Saga、复制状态机、日志复制、安全性、成员变更 | **Mini Raft、Distributed KV Store**；领导者故障、分区、日志不一致测试；线性一致性讨论 |
| S05 高性能与基础设施 | 并发编程、异步 I/O、Reactor、Proactor、线程池、Event Loop、零拷贝、epoll、kqueue、io_uring、内存池、对象池、Lock-Free、性能分析、Benchmark、Profiling、Docker、Kubernetes、云计算、CI/CD、DevOps、可观测性（Logging/Metrics/Tracing）、SRE、容量规划 | Mini API Gateway、Mini Task Scheduler；性能优化前后对照；容器化部署与指标/Trace 演示 |
| S06 大规模系统设计 | 即时通讯、社交 Feed、搜索、文件存储、视频服务、电商、支付、秒杀、多租户、游戏服务器、万人在线游戏、实时协作、高并发 API 平台、分布式任务调度 | 至少 6 个完整设计档案 + 1 个综合答辩：需求/容量估算/API/数据模型/一致性/容错/安全/成本/权衡 |

## 5. 阶段五：人工智能基础（M16～M19）

| 模块 | 核心主题 | 实践与证据 |
| --- | --- | --- |
| AI1 AI 数学基础 | 向量、矩阵、张量、矩阵乘法、特征值/特征向量、导数、偏导数、梯度、链式法则、概率分布、最大似然估计、信息熵、交叉熵、KL Divergence、数值稳定性、优化理论 | 从零推导 + NumPy 数值验证；解释每个公式在神经网络中的位置与数值风险 |
| AI2 机器学习 | 监督/无监督学习、强化学习基础、线性回归、逻辑回归、决策树、随机森林、SVM、聚类、PCA、特征工程、模型评估、过拟合、正则化、梯度下降、损失函数 | 经典算法从零实现与 scikit-learn 对照；偏差/方差、交叉验证与错误分析报告 |
| AI3 深度学习 | 感知机、神经网络、激活函数、前向传播、反向传播、自动微分、CNN、RNN、LSTM、Attention 前置、Normalization、Residual Connection、Optimizer、PyTorch 底层机制 | **Mini Neural Network、Mini Autograd、Mini Optimizer**；梯度检查、训练曲线与失败案例分析 |
| AI4 Attention 与 Transformer | 从向量相似度推导 Attention、Self-Attention、Multi-Head Attention、位置编码、Transformer、训练与推理基础 | **Mini Transformer**；实现并解释张量形状、注意力矩阵、残差与归一化；小任务训练证据 |

## 6. 阶段六：大模型与 AI 工程（M20～M24）

| 模块 | 核心主题 | 实践与证据 |
| --- | --- | --- |
| G01 LLM 基础 | Tokenizer、BPE、Embedding、Positional Encoding、Self-Attention、Multi-Head Attention、RoPE、Transformer Decoder、GPT、MoE、预训练、数据与 Scaling 基础 | **Mini Tokenizer、Mini GPT**；能解释 token→embedding→attention→logits 全流程并做小规模训练 |
| G02 训练、微调与对齐 | 指令微调 SFT、LoRA、QLoRA、RLHF、DPO、GPU 并行计算、CUDA 基础、分布式训练、模型评估 | 小模型 LoRA/SFT 实验与评估报告；显存/吞吐分析；明确区分“跑通 Demo”与“理解机制” |
| G03 推理、部署与推理引擎 | 模型推理、Sampling、KV Cache、Flash Attention、Quantization、Speculative Decoding、GPU 并行计算、模型部署、推理引擎 | **Mini Inference Engine**；KV Cache/采样/量化对比与正确性、延迟、内存测量 |
| G04 AI 工程与检索 | Prompt Engineering、Context Engineering、Structured Output、Function Calling、Tool Calling、Embedding 检索、RAG、Hybrid Search、Reranking、Graph RAG、向量数据库、模型评估、AI 安全基础 | **Mini Vector Database、Mini RAG**；构建小型评估集；测量检索质量、引用正确性与失败案例 |
| G05 Agent、MCP 与 AI 系统 | Agent Memory、Agent Planning、Agent Reasoning、Agent Workflow、Multi-Agent、MCP、Agent Harness、Coding Agent、AI 自动化、Agent 评估、Prompt Injection 防护、权限隔离、Sandbox、AI 基础设施、AI 产品架构 | **Mini Agent、Mini MCP Server、Mini Multi-Agent System、Mini Coding Agent**；工具调用轨迹、权限边界、沙箱与注入攻击测试；综合 AI 系统答辩 |

## 7. 阶段七：专家深化（M25～M36）

| 模块 | 核心主题 | 实践与证据 |
| --- | --- | --- |
| R01 研究方法 | 文献检索与精读、论文复现、实验设计、对照组与基准、统计显著性/噪声、技术英语写作、学术诚信 | 2 篇论文精读报告、1 个可复现实验、1 篇规范 Technical Report |
| R02 方向深化 | 候选题库：操作系统内核（Linux/XNU/xv6）、编译器与 Runtime（LLVM/Swift/CPython）、数据库内核（PostgreSQL/SQLite/RocksDB）、分布式系统（etcd/Raft/Kubernetes）、高性能计算、AI 推理引擎、LLM 训练、AI Agent/Coding Agent | 源码研究报告（记录版本/Commit/位置/调用链/实验）；可运行原型或优化补丁；导师与同伴审查记录（若有） |
| R03 综合研究与开源 | 独立问题定义、系统设计、实现、评估、开源协作、技术报告与答辩 | 综合系统/研究作品集；真实开源 issue/PR/文档/测试贡献或高质量复现研究；36 个月能力复盘与下一阶段计划 |

## 8. 课程质量检查清单

每个学习日生成后、正式开始前检查：目标明确、依赖满足、难度匹配、内容完整、实验可执行、练习对应目标、完成标准可验证、时间符合 60 分钟预算、技术表述有依据、参考资料合法可追溯、与长期路线一致。

每个学习日结束时检查：真实成果、实际耗时、必要考核、薄弱点、复习安排、状态/进度同步、未保存文件、有效 Git 提交与远程同步结果。未通过质量检查先修复，不为赶进度降低质量。
