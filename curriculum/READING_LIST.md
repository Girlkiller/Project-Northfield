# 参考资料与阅读清单（READING LIST）

> 版本：1.0.0 ｜ 建立日期：2026-12-15
>
> 优先使用官方文档、标准、RFC、大学公开课程、权威教材、学术论文与成熟开源项目源码。**本仓库只保存链接、索引与必要短引用，不下载或提交受版权保护的整书、付费课程或未授权资料。** 外部链接在初始化时做过可访问性检查（HTTP 响应）；若日后失效，请在官方站点内检索最新入口，并在学习笔记中记录查阅日期与版本。

## 1. 当前阶段（M01～M03）优先资料

| 资料 | 作者 / 机构 | 链接 | 适用模块与用法 |
| --- | --- | --- | --- |
| *Computer Systems: A Programmer's Perspective*（CS:APP, 3rd ed.） | Randal E. Bryant, David R. O'Hallaron / CMU | <https://csapp.cs.cmu.edu/> | F01～F04：第 1 章系统全景、第 2 章信息表示、第 3 章程序机器级表示、第 6 章存储层次、第 8～10 章异常/虚拟内存/I-O；**仅读合法持有版本，不复制正文** |
| *Operating Systems: Three Easy Pieces*（OSTEP，免费在线） | Remzi H. Arpaci-Dusseau, Andrea C. Arpaci-Dusseau / UW–Madison | <https://pages.cs.wisc.edu/~remzi/OSTEP/> | F05、阶段二并发：虚拟化、并发、持久化；按主题选读 |
| Nand2Tetris | Shimon Schocken, Noam Nisan | <https://www.nand2tetris.org/> | F03/F04：从逻辑门到 CPU 的构造思路；与 Mini CPU 实验互相参照，不照抄答案 |
| CS61C（Computer Architecture） | UC Berkeley | <https://cs61c.org/> | F02～F04：数据表示、RISC-V、流水线、Cache 补充课程 |
| CS50x | Harvard University | <https://cs50.harvard.edu/x/> | C 与算法基础补强（若诊断显示 C 基础不足） |
| MIT 6.1810 Operating System Engineering 与 xv6-riscv | MIT PDOS | <https://pdos.csail.mit.edu/6.1810/> · <https://github.com/mit-pdos/xv6-riscv> | F05、M02～M03：系统调用、进程、页表、文件系统源码研究起点；记录所读 Commit |
| *What Every Computer Scientist Should Know About Floating-Point Arithmetic* | David Goldberg / Oracle 归档 | <https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html> | Day 005 延伸：浮点舍入、精度与边界；初读选读摘要，不要求一次读完 |
| RFC Editor（IETF 标准文档） | IETF / RFC Editor | <https://www.rfc-editor.org/> | F06：查 RFC 791（IP）、793（TCP 原始规范，配合现代 RFC 更新阅读）、9110 系列（HTTP 语义）等；阅读时记录 RFC 编号与日期 |
| Arm 开发者文档 | Arm | <https://developer.arm.com/documentation/> · <https://www.arm.com/architecture> | Day 023～026：AArch64 指令、调用约定与架构参考；以实验机器架构为准 |
| Clang 命令指南 | LLVM Project | <https://clang.llvm.org/docs/CommandGuide/clang.html> | LAB 001：`-S`、`-c`、`-O0`、`-arch`、sanitizer 等选项的官方说明 |
| 本机手册 `man clang`、`man ld`、`man otool`、`man nm`、`man size` | Apple / 本机系统 | 终端命令 | 以本机版本为准，验证链接器、目标文件工具行为 |

## 2. 阶段二～三（M04～M10）资料

| 资料 | 作者 / 机构 | 链接 | 适用模块与用法 |
| --- | --- | --- | --- |
| *Crafting Interpreters*（免费在线） | Robert Nystrom | <https://craftinginterpreters.com/> | L02：树遍历解释器与字节码 VM 两类实现；Mini Interpreter/VM 的设计参照，需独立实现 |
| CS144（Introduction to Computer Networking） | Stanford University | <https://cs144.github.io/> | F06/L04：TCP、可靠传输、网络编程与 HTTP Server 前置 |
| CMU 15-445/645（Database Systems） | Carnegie Mellon University | <https://15445.courses.cs.cmu.edu/> | D01～D03：存储、索引、查询执行与并发控制；课程年份与项目要求以官网为准 |
| *Designing Data-Intensive Applications*（DDIA） | Martin Kleppmann | <https://dataintensive.net/> | D01～D05、S03：存储引擎、复制、分区、事务与分布式系统权衡；仅读合法持有版本 |
| SQLite Documentation / Source | SQLite | <https://sqlite.org/docs.html> · <https://sqlite.org/src/doc/trunk/README.md> | D01～D03：最小可读存储引擎与 SQL 实现源码研究 |
| PostgreSQL Documentation | PostgreSQL Global Development Group | <https://www.postgresql.org/docs/> | D02～D03：事务、MVCC、查询优化器与实际执行计划 |
| Redis Documentation | Redis | <https://redis.io/docs/latest/> | D04：数据结构、持久化、过期与淘汰策略 |
| RocksDB | Meta / RocksDB 社区 | <https://github.com/facebook/rocksdb> | D01：LSM-Tree 实现与性能权衡 |
| RFC Editor | IETF | <https://www.rfc-editor.org/> | F06/L04：HTTP/1.1、HTTP/2、HTTP/3、QUIC、TLS 相关 RFC；以官方编号为准 |

## 3. 阶段四（M11～M15）资料

| 资料 | 作者 / 机构 | 链接 | 适用模块与用法 |
| --- | --- | --- | --- |
| MIT 6.5840（Distributed Systems） | MIT PDOS | <https://pdos.csail.mit.edu/6.5840/> | S03/S04：Raft、复制、故障容错实验设计；不照抄实验答案 |
| etcd | etcd 社区 | <https://github.com/etcd-io/etcd> | S04：Raft 工程实现、Watch、事务与运维；先读文档再定位源码 |
| Kubernetes Documentation / Source | CNCF / Kubernetes | <https://kubernetes.io/docs/home/> · <https://github.com/kubernetes/kubernetes> | S05：声明式系统、控制器、调度与可观测性；从最小概念模块切入 |
| PostgreSQL Documentation（事务隔离章节） | PostgreSQL Global Development Group | <https://www.postgresql.org/docs/> | S03/S04：隔离级别与 MVCC 工程实现对照 |
| RFC Editor | IETF | <https://www.rfc-editor.org/> | 分布式系统协议与安全相关标准检索 |

## 4. 阶段五～六（M16～M24）资料

| 资料 | 作者 / 机构 | 链接 | 适用模块与用法 |
| --- | --- | --- | --- |
| CS229（Machine Learning） | Stanford University | <https://cs229.stanford.edu/> | AI1/AI2：监督学习数学基础、偏差-方差、生成/判别模型 |
| CS231n（Deep Learning for Computer Vision） | Stanford University | <https://cs231n.stanford.edu/> | AI3：反向传播、CNN、优化与可视化直觉 |
| CS224N（NLP with Deep Learning） | Stanford University | <https://web.stanford.edu/class/cs224n/> | AI4/G01：注意力、Transformer、语言模型与 NLP 基础 |
| CS336（Language Modeling from Scratch） | Stanford University | <https://cs336.stanford.edu/> · <https://stanford-cs336.github.io/> | G01～G03：从零实现语言模型、训练、缩放与推理系统 |
| PyTorch Source & Docs | PyTorch Foundation | <https://github.com/pytorch/pytorch> | AI3/G02：张量、自动微分、优化器与分布式训练底层机制；从最小模块切入 |
| nanoGPT | Andrej Karpathy | <https://github.com/karpathy/nanoGPT> | G01：紧凑 GPT 训练代码阅读；在完成 Mini GPT 后作为对照而非复制答案 |
| llama.cpp | ggml-org / 社区 | <https://github.com/ggml-org/llama.cpp> | G03：量化、KV Cache、CPU/GPU 推理工程；重点读最小推理路径与文档 |
| Model Context Protocol Specification Repository | MCP 项目 | <https://github.com/modelcontextprotocol/modelcontextprotocol> | G05：协议规范、消息与能力协商；以仓库当前版本与日期为准 |

## 5. 源码研究候选对象

研究前记录：项目版本/Commit、研究主题、源码位置、数据结构、关键函数、调用关系、运行流程、设计原因、权衡、验证实验与个人理解；**不要求一次阅读整个大型项目**。参考 [research/README.md](../research/README.md) 与 [源码研究模板](../templates/SOURCE_RESEARCH.md)。

| 方向 | 源码对象 | 官方入口 | 建议切入阶段 |
| --- | --- | --- | --- |
| 操作系统 | xv6-riscv、Linux、XNU | <https://github.com/mit-pdos/xv6-riscv> · <https://github.com/torvalds/linux> · <https://github.com/apple-oss-distributions/xnu> | M02～M03 起（xv6 → Linux/XNU 最小子系统） |
| 编译器与语言 | LLVM、Swift、CPython、Go、Rust | <https://github.com/llvm/llvm-project> · <https://github.com/swiftlang/swift> · <https://github.com/python/cpython> · <https://github.com/golang/go> · <https://github.com/rust-lang/rust> | M06 起 |
| 数据库与存储 | SQLite、PostgreSQL、Redis、RocksDB | <https://sqlite.org/src/doc/trunk/README.md> · <https://github.com/postgres/postgres> · <https://github.com/redis/redis> · <https://github.com/facebook/rocksdb> | M07～M09 |
| 分布式与云原生 | etcd、Kubernetes | <https://github.com/etcd-io/etcd> · <https://github.com/kubernetes/kubernetes> | M13～M14 |
| AI 与大模型 | PyTorch、nanoGPT、llama.cpp | <https://github.com/pytorch/pytorch> · <https://github.com/karpathy/nanoGPT> · <https://github.com/ggml-org/llama.cpp> | M18～M24 |

## 6. 阅读与引用规则

1. **区分来源等级**：标准/官方文档/源码/同行评审论文 > 权威教材/大学课程 > 高质量工程博客 > 二手总结。二手资料用于建立直觉时，关键结论回到原始来源验证。
2. **记录可复现信息**：标题、作者/机构、链接、版本或 Commit、查阅日期、适用范围、自己的理解；不要只复制原文。
3. **技术英语训练**：每个学习日从资料中提取 2～4 个核心术语；阶段一以读懂文档与源码注释为主，逐步过渡到 RFC 与论文。
4. **不虚构引用**：没有实际访问或无法确认的内容标注“未核实”；书籍只写章节主题与合法获取入口，不复制正文。
5. **版本与平台意识**：命令输出、汇编、性能与系统行为随 OS、编译器、架构、优化级别而变；实验记录必须写明实际环境，不能把本机结果当作普适事实。
