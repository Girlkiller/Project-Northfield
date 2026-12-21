# Changelog

本文件记录项目层面的重要变更；课程内容与顺序调整另见 [curriculum/CURRICULUM_CHANGELOG.md](curriculum/CURRICULUM_CHANGELOG.md)。

## [Unreleased]

### Completed — 2026-12-21（Day 001 学习完成并归档）

- 学习者完成 Day 001《计算机系统全景：一行代码的旅程》（`day-001`，`CS-ARCH-001`）：实际学习跨 2026-12-16、12-18、12-20、12-21 分次进行；学习者自报累计“两个多小时”（未精确计时，归档按保守下限 120 分钟记录）。
- 完成真实 LAB 001 步骤 1～5（编译运行、`-O0` 汇编观察、目标文件与 `nm -m`、手动链接与 `file`/`otool -L`、`-O0` vs `-O2` 对比与运行验证）；可选步骤 6（`-E` 预处理）未执行；分析题 Q1～Q5 已作答。
- 完成核心考核 C1～C4：C1/C2/C3 首次或局部存在真实误区（`bl`/`ret`/Link Register、`.o` 与可执行文件、动态库链接时/运行时绑定、CPython bytecode/解释器跨平台、故障层次归因等），均保留原始错误记录，经 Level 3 原理补强与变式/短复测后通过；C4 为形成性真实疑问（已转录 NOTES A4 作为后续学习种子）。
- 知识点 `CS-ARCH-001` 判定为 **L2（理解原理；经补强与复测达成，首次巩固期）**；进入间隔复习，首次复习排程 2026-12-22（P1）。
- 登记薄弱点 WK-001～WK-005（WK-001～004 `MONITOR`，WK-005 `OPEN` 非阻塞）、错题 ERR-001～ERR-005（`REVIEW`，待连续独立复测）；同步 ASSESSMENT/LAB/NOTES/SUMMARY/README/EXERCISES、知识文件、技能矩阵（计算机组成与数字逻辑 L2；编译原理与编程语言 L1 起点；其余仍为未评估）、进度、复习队列、会话日志、运行状态与交接记录。
- 学习者的 `code/learner/hello_layers.c` 保留为学习源文件；构建产物（可执行文件、`.s`、`.o`、`.dSYM` 等）由 `.gitignore` 精确忽略，不提交 Git；关键真实输出保存在 NOTES/LAB。
- Day 002～Day 030 仍为规划，未生成课程目录；下一步先处理 2026-12-22 首次复习，再按学习者节奏准备 Day 002。

### Added — 2026-12-15（项目初始化）

- 在空工作目录中初始化 Project Northfield 项目结构与 Git 仓库（默认分支 `main`）。
- 完整保存 `MASTER_PROMPT.md`（V1.0，直接取自本次会话的原始用户消息，未删节）。
- 建立 `AGENTS.md` 跨工具执行规范，以及 Mentor、Teacher、Lab Assistant、Examiner、Architect、Researcher 六个 OpenCode Agent 配置。
- 建立 24～36 个月长期路线、课程大纲、知识依赖图、阶段/月度里程碑、阅读清单、前 30 个学习日详细计划与第一周课程框架。
- 建立学习者档案、技能矩阵、进度、薄弱点、错题、间隔复习队列、初始能力诊断方案。
- 建立 19 个知识领域入口及首个知识点 `CS-ARCH-001 计算机系统全景`。
- 准备 Day 001 完整课程：`README.md`、`LESSON.md`、`LAB.md`、`EXERCISES.md`、`NOTES.md`、`ASSESSMENT.md`、`SUMMARY.md`、示例代码与合法参考资料索引。
- 建立每日课程、知识点、项目、源码研究、周复盘、月复盘模板及 Python 标准库辅助脚本 `tools/northfield.py`。
- 建立 `CURRENT_STATE.json`、`HANDOFF.md`、`SESSION_LOG.md` 持久化恢复机制。

### Known limitations

- Git 远程仓库已按学习者要求改用 SSH（`git@github.com:Girlkiller/Project-Northfield.git`），首次 HTTPS 认证失败记录保留；后续每次归档仍按实际 Push 结果记录，不预写成功、不强制推送。
- Day 001 已完成；Day 002～Day 030 仅规划，后续按真实进度逐日准备，不批量生成。
- 仅对 `CS-ARCH-001` 有真实评估证据（L2 首次巩固期）；其他领域仍为 `L0（未评估）`，需后续逐领域收集证据，不因开发经验假定掌握。
- 学习总时长为学习者自报估计（“两个多小时”），未精确计时；归档按保守下限 120 分钟记录，不虚构分项分钟。
