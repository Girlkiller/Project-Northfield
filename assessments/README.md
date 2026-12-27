# 考核体系（ASSESSMENTS）

> 最近更新：2026-12-27（`CS-ARCH-001` 短间隔复测完成）｜ 已进行考核：**1 个学习日（Day 001）** ｜ 已通过考核：**1 个学习日（Day 001，经补强与变式/短复测）** ｜ 已完成学习日：1
>
> 考核的目标是收集**真实能力证据**并指导下一步学习，不是用分数制造压力。等级标准见 [AGENTS.md](../AGENTS.md) 第 4 节，考核日程见 [DAILY_SCHEDULE.md](../curriculum/DAILY_SCHEDULE.md) 与 [MILESTONES.md](../curriculum/MILESTONES.md)。

## 1. 证据类型

| 证据 | 能说明什么 | 不能单独说明什么 |
| --- | --- | --- |
| 独立回答 / 口头解释 | 概念是否清晰、因果链是否完整（L1～L2） | 能否动手实现 |
| 手工推导 / 白板题 | 是否理解原理、能否迁移（L2～L3） | 大型工程中的实现与调试能力 |
| 独立代码 / 项目模块 | 能否实现、测试、调试（L3） | 是否理解替代方案与性能边界 |
| 实验结果 / Benchmark / Profile | 能否用证据验证假设（L3～L4） | 结果是否可复现需看记录与环境 |
| 变式题 / 陌生场景应用 | 是否真正掌握而非记住例题（L3～L4） | — |
| 源码分析 / 系统设计 / 权衡答辩 | 深度理解与复杂问题解决（L4） | — |

**硬规则**：没有实际作答、实验或代码证据，不标记通过；不把 AI 的解答、AI 写的代码或课程正文当成学习者成果；AI 不替学习者回答考核题。提示后答对需记录提示等级；完整参考答案之后必须安排新的独立变式题。

## 2. 考核类型与文件约定

| 类型 | 触发 | 记录位置 | 当前状态 |
| --- | --- | --- | --- |
| 初始能力诊断（Baseline） | Day 001 起轻量分散进行 | 方案：[baseline/DIAGNOSTIC_PLAN.md](baseline/DIAGNOSTIC_PLAN.md)；实际结果写入各学习日 `ASSESSMENT.md`、技能矩阵与档案 | 进行中（Day 001 D1～D3 已完成；后续窗口待进行） |
| 每日考核 | 每个学习日结束前 | `daily/month-XX/day-XXX/ASSESSMENT.md` | Day 001 已完成（C1/C2/C3 经补强/复测通过，C4 形成性；`CS-ARCH-001` L2 首次巩固期） |
| 周考核 | 每约 7 个学习日（M01：Day 007/014/021/028） | `assessments/weekly/WEEK-001.md` 等（首次考核时创建目录与文件）；复盘摘要写入 `reviews/weekly/` | 未进行 |
| 月考核 | 每约 30 个学习日（M01：Day 030） | `assessments/monthly/M01.md` 等；复盘摘要写入 `reviews/monthly/` | 未进行 |
| 阶段考核 | 每个阶段结束 | `assessments/milestones/GATE-1.md` 等；证据汇总与答辩记录 | 未进行 |

> Git 不追踪空目录，因此 `weekly/`、`monthly/`、`milestones/` 在首次有真实记录时创建，不预建无内容占位。

## 3. 通过标准与未通过处理

- **每日通过**：核心目标均有独立证据；核心题无关键概念错误；实验真实执行并记录；能解释“为什么”而不只是照步骤完成；如使用提示，须在通过记录中注明提示等级与是否需要变式复测。
- **周考核通过**：本周核心知识在闭卷/低提示条件下可回忆、可解释、可做变式；错题已订正并完成至少一次变式复测；实验记录完整。
- **月考核通过**：综合理论、独立实现/演示、Debug、知识关联与项目验收均达到要求；里程碑证据可复现；不存在阻塞下一月的未解决前置缺口。
- **阶段门通过**：见 [MILESTONES.md](../curriculum/MILESTONES.md) 的阶段门总览与通过条件；必要时进行口头答辩/作品集审查。
- **未通过**：如实记录 `NEEDS_REVIEW` / 未完成项与原因 → 更新薄弱点、错题与复习队列 → 安排补课、重做或变式题 → 复测通过后再标 `COMPLETED`。不惩罚诚实，不奖励虚假通过。

## 4. 通用记录模板

每次重要考核至少记录：考核类型与日期、学习日/阶段、考核目标与题目、学习者实际回答/独立代码/实验证据、正确性与原理理解程度、独立完成程度、使用提示等级、薄弱知识点、掌握等级判定、是否达到目标、是否需要补学、是否允许进入下一学习日、下一步行动。可使用 [考核模板](../templates/day/ASSESSMENT.md) 与 [周复盘模板](../templates/WEEKLY_REVIEW.md)/[月复盘模板](../templates/MONTHLY_REVIEW.md)。

## 5. 当前状态

- 初始诊断已完成 Day 001 D1～D3（不计分，用于调整教学），记录在 [Day 001 ASSESSMENT.md](../daily/month-01/day-001/ASSESSMENT.md) 与 [CS-ARCH-001 知识文件](../knowledge/computer-architecture/CS-ARCH-001-computer-system-overview.md)；其他领域仍为 `L0（未评估）`。
- Day 001 考核页已按真实回答与实验证据填写并完成评估：C1/C2/C3 经补强与变式/短复测通过，C4 形成性完成；`CS-ARCH-001` 判定 **L2**（首次巩固期，2026-12-21）；首次间隔复习原排程 2026-12-22，实际 2026-12-23～26 完成（Q1–Q3 独立正确，Q4 缓冲/刷新反复，Q5 首答误判后短复测正确）；2026-12-27 短间隔复测完成（Q1/Q3/Q4 独立正确，Q2 验证流程部分精确；整体通过但 `ERR-006` 仍需直接确认）；维持 L2，不升 L3；下次复习 **2026-12-30**（+3 天，P1；见 [Day 001 ASSESSMENT](../daily/month-01/day-001/ASSESSMENT.md) 第 7、8 节与 [REVIEW_QUEUE.md](../profile/REVIEW_QUEUE.md)）。
- Day 001 薄弱点/错题已登记：[WEAKNESSES.md](../profile/WEAKNESSES.md)（累计 WK-001～WK-005；WK-001～003 `RESOLVED`，WK-004/005 `IN_REVIEW`）、[MISTAKES.md](../profile/MISTAKES.md)（累计 ERR-001～ERR-007；ERR-001/002/003/004/007 `RESOLVED`，ERR-005/006 `REVIEW`）；任何后续考核结论以实际证据为准，并同步到 [SKILL_MATRIX.md](../profile/SKILL_MATRIX.md)、[PROGRESS.md](../profile/PROGRESS.md)、上述档案与复习队列。
- Day 002～Day 030 尚未考核；周/月/阶段考核未进行；计划中的考试目录不预建空占位。
