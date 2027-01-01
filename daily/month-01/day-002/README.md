# Day 002 · 二进制、十六进制与数据表示

> 学习日编号：Day 002（`day-002`，全局第 2 个学习日）｜ 所属阶段：阶段一：计算机底层基础 ｜ 所属月份：`month-01`
>
> 计划学习日期：待定（弹性学习日，按实际开始记录）｜ 实际学习日期：2026-12-28 开始（未精确计时）｜ 当前状态：`IN_PROGRESS`
>
> **学习者已开始**：课程材料已完整准备；学习者于 2026-12-28 完成诊断题 D1～D3（原话见 [ASSESSMENT.md](ASSESSMENT.md) 第 3 节与 [NOTES.md](NOTES.md) A1），目前正在交互学习中。只有真实完成学习、实验与必要考核后才可标记 `COMPLETED`；实验输出、核心题答案、耗时与掌握等级不在真实发生前预填。

## 1. 课程标题

**二进制、十六进制与数据表示**（Binary, Hexadecimal, and Data Representation）

## 2. 前置知识

- **`CS-ARCH-001 计算机系统全景`（Day 001，L2 首次巩固期）**：能用自己的话说出“指令与数据最终以二进制形式存放在存储器中”，并能串联源码→汇编→目标文件→链接→可执行文件→加载/进程→CPU 取指/译码/执行的大致链路。若该部分不熟，先回看 [Day 001 LESSON](../day-001/LESSON.md) 第 4、5 节；本课不重新讲完整编译链路。
- **基本终端与 C 编译运行**：会用 `cd`、`ls`、`cp` 在目录中操作，能用 `clang` 编译并运行一个短小的 C 程序（Day 001 LAB 已实践）。若命令细节不熟，按 [LAB.md](LAB.md) 第 3 节逐步执行。
- **基础数学**：理解十进制中“个位、十位、百位”的位值含义与乘方；不要求额外数学基础。
- **C 语言**：不要求熟练。示例只用 `printf`、无符号定宽类型与 `sizeof`，LAB 会说明每一行；今天**不使用有符号负数**。
- **今日边界**：不推导补码（Day 003）、不讨论有符号溢出规则（Day 004）、不展开 IEEE 754 浮点（Day 005）、不学习位运算语法（Day 006）、不讨论多字节数据的字节序（Day 016）。

## 3. 学习目标

完成本学习日后，学习者应当能够：

1. **解释记数制与二进制/十六进制**：从位置记数制出发，用自己的话说明为什么计算机的数字逻辑以二进制为基础、0/1 与物理状态是什么关系；从 `16 = 2^4` 推导为什么 1 个十六进制位对应 4 位二进制，并说明 1 字节、32 位、64 位各需几个十六进制位。
2. **独立完成转换并验证**：对 8、16、32 位范围内的整数，独立完成十进制 ↔ 二进制 ↔ 十六进制的转换（除基取余、按位权展开、从右向左每 4 位分组），写出固定宽度位模式与前导零，并会用第二种方法交叉验证。
3. **区分位、字节、字与容量**：准确区分 bit、byte / octet、word / word size；写出 `n` 位无符号整数的位模式数量 `2^n` 与最大值 `2^n − 1`，计算 8/16/32 位的范围与容量；说明 C 的 `int` 为什么不一定是机器字，知道用 `sizeof`、`CHAR_BIT` 与 `<stdint.h>` 验证实现细节。
4. **真实实验观察**：按 [LAB.md](LAB.md) 在 `code/learner/` 中亲自复制、修改、编译、运行示例，如实记录本机 `CHAR_BIT`、常见类型的 `sizeof` 与定宽类型的十进制/十六进制输出；解释 `%X`、`%02X`、`%04X`、`%08X` 的宽度、前导零与格式说明符/实参类型匹配要求（理解类型不匹配的未定义行为风险）。
5. **解释位模式与迁移**：用自己的话说明“位模式本身没有固有含义，类型、编码、字段划分与上下文决定解释”；能结合 `0x41`（无符号整数 65 / ASCII `'A'`）等例子说明，并完成至少一道颜色、地址或协议字段类的变式迁移。

## 4. 对应知识点编号

- 新知识点：`CS-BIN-001 二进制与十六进制` — [知识库文件](../../../knowledge/computer-architecture/CS-BIN-001-binary-and-hexadecimal.md)（课程准备时建立：`status: prepared`、`mastery: L0`、`masteryEvidence: none`；尚无学习证据）。
- 新知识点：`CS-BIN-002 位、字节与数据表示` — [知识库文件](../../../knowledge/computer-architecture/CS-BIN-002-bits-bytes-data-representation.md)（同上：`prepared` / `L0` / 无证据）。
- 依赖关系：`CS-BIN-001` 依赖 `CS-ARCH-001`；`CS-BIN-002` 依赖 `CS-BIN-001`（见 [KNOWLEDGE_GRAPH.md](../../../curriculum/KNOWLEDGE_GRAPH.md)）。后续直接使用它们的有 `CS-BIN-003`、`CS-BIN-004`、`CS-BIN-005`、`CS-BIN-006`、`CS-LOGIC-001`、`CS-MEM-001`、`CS-MEM-002` 等，均在后续学习日按进度准备。

## 5. 今日时间安排（默认 60 分钟）

| 时间 | 环节 | 具体内容 |
| --- | --- | --- |
| 00–05 分钟 | 恢复、定向与初始说明 | 确认当前状态（`READY`、今日 2026-12-27 无到期复习）；说明主题、目标、时间与完成标准 |
| 05–15 分钟 | 诊断与前置检查 | 完成 [ASSESSMENT.md](ASSESSMENT.md) 诊断题 D1～D3 与 [NOTES.md](NOTES.md) A1 的学习前预测（允许答“不知道”；写错是诊断证据，不计失败）；必要时补 Day 001 前置 |
| 15–35 分钟 | 新知识与底层原理 | 跟随 [LESSON.md](LESSON.md) 交互学习：位置记数制与二进制 → 进制转换 → 十六进制 4 位分组 → bit/byte/word/位模式与解释；关键节点暂停，用自己的话回答检查点，不一次倾倒整课 |
| 35–53 分钟 | 实验 LAB 002 与课内练习 | 按 [LAB.md](LAB.md) 在 `code/learner/` 先预测再运行示例，记录真实输出；完成 [EXERCISES.md](EXERCISES.md) 课内必做部分（E2-1～E2-4 视时间纳入；编程 E2-7 与 Debug E2-8 可按课堂节奏选做或课后巩固，未完成不虚报） |
| 53–58 分钟 | 核心考核 | 独立完成 [ASSESSMENT.md](ASSESSMENT.md) 核心题 C1～C4；需要提示时按 Level 1～6 记录等级，不直接索要答案 |
| 58–60 分钟 | 总结、归档与下一步 | 核对 [SUMMARY.md](SUMMARY.md)、NOTES 与 LAB 实际记录；更新真实状态、复习队列、知识文件、技能矩阵与 Git；明确下一学习日建议 |

> **弹性说明**：以上是 60 分钟基准。若边读边做实验超过 60 分钟，在真实中断处记录 `PAUSED` 或 `IN_PROGRESS`，下次继续使用同一个 `day-002/` 目录，不跳步、不虚报完成。若诊断显示前置不足，优先补 `CS-ARCH-001` 相关部分，不压缩理解。实际日期与耗时只按真实发生记录，不预先填写。

## 6. 任务清单

- [ ] **任务 1｜定向与前置检查**：阅读本节；回答 [ASSESSMENT.md](ASSESSMENT.md) 诊断题 D1～D3（已于 2026-12-28 完成，不计分/允许不知道）；完成 [NOTES.md](NOTES.md) A1 学习前预测（`sizeof(int)` 预测已记录，其余待补）。
- [ ] **任务 2｜交互学习**：按导师节奏学习 [LESSON.md](LESSON.md)，在每个关键节点暂停并用自己的话回答检查点；记录 A2 解释与 A4 疑问。
- [ ] **任务 3｜LAB 002**：在 `code/learner/` 复制、修改、编译、运行 `inspect_sizes.c`；先预测再观察，把真实命令与输出记入 [NOTES.md](NOTES.md) A3 与 [LAB.md](LAB.md) 第 7 节；完成 LAB 分析题 Q1～Q5。
- [ ] **任务 4｜课内练习与编程/Debug**：完成 [EXERCISES.md](EXERCISES.md) 课内必做部分；独立创建 `code/learner/hex_table.c`；分析并可选修正 `debug_fmt.c`；记录真实输出与任何错误/修正。
- [ ] **任务 5｜核心考核**：独立完成 [ASSESSMENT.md](ASSESSMENT.md) 核心题 C1～C4；保留提示等级与原始错误记录（如有）。
- [ ] **任务 6｜复盘与归档**：与导师核对 [SUMMARY.md](SUMMARY.md)，更新真实状态、复习队列、知识文件与 Git；如实报告 Commit/Push 结果。

## 7. 完成标准

只有同时满足以下条件，Day 002 才可由导师标记为 `COMPLETED`（仅部分完成时按真实情况记 `IN_PROGRESS` / `PAUSED` / `PENDING_ASSESSMENT` / `NEEDS_REVIEW`）：

- [ ] **概念解释**：能用**自己的话**解释二进制/十六进制、`16 = 2^4` 的 4 位分组、bit/byte/word、无符号范围与“位模式 + 解释规则”；无“十六进制数值比二进制更大/更精确”“`int` 在 64 位机上一定是 8 字节”“位本身自带类型”等关键误解。**证据**：C1、C4 与 NOTES A2。
- [ ] **转换与推导**：独立、正确地完成 8/16/32 位范围内的十进制/二进制/十六进制转换，写出步骤并用第二种方法验证；写出固定宽度位模式与前导零；正确推导 `n` 位无符号模式数与最大值。**证据**：C2 与 EXERCISES E2-3/E2-5/E2-6。
- [ ] **实验证据**：LAB 要求的学习者步骤由本人实际执行，`NOTES.md` A3 与 `LAB.md` 第 7 节记录真实命令、输出、预测 vs 实际与至少一处差异/修正；不是照抄 LAB 第 5/6 节预期或导师预检输出。**证据**：LAB 第 7 节、NOTES A3/A5 与 `code/learner/` 源文件。
- [ ] **迁移与解释**：能在 `0x41`、颜色/地址/协议字段等新例子中区分“位模式”与“解释”，说明类型/格式说明符/编码与上下文的作用；能解释格式说明符不匹配的风险。**证据**：C3、C4 与 EXERCISES E2-9。
- [ ] **独立考核**：ASSESSMENT 核心题 C1～C4 独立完成；若曾出现错误，经补强/变式后能独立复测通过；没有剩余关键误区。**证据**：ASSESSMENT 第 3～5 节与 SESSION_LOG。
- [ ] **过程真实**：未把 AI 生成的文字、示例代码或预检输出冒充为学习者独立成果；未伪造耗时、实验输出或掌握等级；提示等级如实记录。
- [ ] **归档完整**：SUMMARY、NOTES、ASSESSMENT、CURRENT_STATE、PROGRESS、SKILL_MATRIX、WEAKNESSES、MISTAKES、REVIEW_QUEUE、知识文件与知识索引按真实证据同步；Git 提交与同步结果按实际汇报。

> `READY` 仅表示课程已准备；课程生成、示例预检或“时间到了”都不构成完成或掌握证据。未达标时记录具体未达标项与原因，安排补做/变式/复测；不把生成课程冒充学习完成。

## 8. 相关材料

| 文件 | 用途 | 填写者 |
| --- | --- | --- |
| [LESSON.md](LESSON.md) | 完整可独立阅读的教学材料（位值原理、转换推导、位/字节/字、位模式与解释、图解、术语与参考资料） | 导师准备；学习者可批注/提问 |
| [LAB.md](LAB.md) | 实验目的、环境、可执行步骤、预期结果（概念层面）、AI 环境预检记录、学习者实际结果填写区、分析题 Q1～Q5 | 导师准备；实际结果由学习者执行并记录 |
| [EXERCISES.md](EXERCISES.md) | 基础理解、推导、编程、Debug 与变式练习（不直接给答案；按提示等级求助） | 导师准备；学习者独立完成 |
| [NOTES.md](NOTES.md) | 严格区分：学习者原始笔记（A 区）/ AI 整理笔记（B 区）/ AI 补充内容（C 区） | 学习者为主；导师只补充并明确标注 |
| [ASSESSMENT.md](ASSESSMENT.md) | 诊断题 D1～D3、核心考核题 C1～C4、学习者实际回答、导师评估与掌握判定（当前未评估） | 题目导师准备；回答学习者；评估导师依据证据 |
| [SUMMARY.md](SUMMARY.md) | 学习总结、真实耗时、未解决问题、复习安排与下一步（当前 `READY`，结果区待学习后填写） | 学习后与导师共同如实填写 |
| [code/examples/inspect_sizes.c](code/examples/inspect_sizes.c) | 导师准备的 C 观察程序（`CHAR_BIT`、`sizeof`、定宽无符号类型、十六进制与宽度显示） | 导师准备并已预检 |
| [code/examples/README.md](code/examples/README.md) | 示例代码区说明（示例不是学习者成果） | 导师维护 |
| [code/learner/README.md](code/learner/README.md) | 学习者独立实验代码区说明（AI 默认不写入/覆盖） | 导师维护；学习者在其中创建/复制文件 |
| [resources/README.md](resources/README.md) | 合法参考资料、官方文档入口与查阅说明（只保留链接与索引，不复制受版权保护正文） | 导师维护 |

## 9. 下一步与相关链接

- **当前状态**：`IN_PROGRESS`（2026-12-28 开始，2026-12-29/12-31 与 2027-01-01 继续；位值、十进制→二进制、4 位分组与 bit/byte/word 小检查均已订正复测通过；2026-12-31 位模式/前导零/显示宽度小检查也已订正复测通过：`173=0x00AD`、`%X/%04X/%08X` 输出 `AF`/`00AF`/`000000AF` 且不改变数值或存储宽度、存储宽度由类型决定而显示宽度由格式说明符决定；ERR-010/WK-008 第一次独立复测正确，1/2 连续正确）。`CS-ARCH-001` 原定 2026-12-30 的逾期间隔复习已于 2027-01-01 补正后完成，但**非独立通过**（Q1/Q2.3/Q3.1/Q3.2 经反馈/示例补正，Q4 基本正确；维持 L2，连续正确 0、遗忘/错误 2；下次短间隔独立复测 2027-01-02，P1）。下一步：进入 LAB 002（在 `code/learner/` 亲自运行 `inspect_sizes.c`）、练习与核心考核 C1～C4。
- **后续学习日（仅计划，尚未生成）**：Day 003《有符号整数与补码》（`CS-BIN-003`）— 见 [DAILY_SCHEDULE.md](../../../curriculum/DAILY_SCHEDULE.md) 与 [KNOWLEDGE_GRAPH.md](../../../curriculum/KNOWLEDGE_GRAPH.md)。**待 Day 002 按真实进度完成后再准备，不提前生成 Day 003～030。**
- **间隔复习**：Day 001 的 `CS-ARCH-001` 原定 2026-12-30 的逾期间隔复习已于 2027-01-01 补正后完成（非独立通过）；下次 **2027-01-02**（+1 天短间隔独立复测，P1，重点 `ERR-005`/`ERR-006`/`WK-004`/`WK-005`，详见 [REVIEW_QUEUE.md](../../../profile/REVIEW_QUEUE.md)）。Day 002 完成并考核后，再按真实日期登记 `CS-BIN-001`/`CS-BIN-002` 的复习排程；现在不预填。
- **知识库**：[CS-BIN-001 二进制与十六进制](../../../knowledge/computer-architecture/CS-BIN-001-binary-and-hexadecimal.md)（`L0`，未评估）｜ [CS-BIN-002 位、字节与数据表示](../../../knowledge/computer-architecture/CS-BIN-002-bits-bytes-data-representation.md)（`L0`，未评估）｜ [知识库索引](../../../knowledge/INDEX.md)
- **学习档案与状态**：[当前状态](../../../state/CURRENT_STATE.json) ｜ [交接记录](../../../state/HANDOFF.md) ｜ [学习者档案](../../../profile/LEARNER_PROFILE.md) ｜ [技能矩阵](../../../profile/SKILL_MATRIX.md) ｜ [进度](../../../profile/PROGRESS.md) ｜ [薄弱点](../../../profile/WEAKNESSES.md) ｜ [错题](../../../profile/MISTAKES.md) ｜ [复习队列](../../../profile/REVIEW_QUEUE.md)
- **项目与长期路线**：实践项目 [项目索引](../../../projects/INDEX.md)（Mini CPU 计划 Day 029～030，当前未启动）｜ [M01 30 日计划](../../../curriculum/DAILY_SCHEDULE.md) ｜ [M01 知识依赖图](../../../curriculum/KNOWLEDGE_GRAPH.md) ｜ [阶段里程碑](../../../curriculum/MILESTONES.md)
