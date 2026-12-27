# Changelog

本文件记录项目层面的重要变更；课程内容与顺序调整另见 [curriculum/CURRICULUM_CHANGELOG.md](curriculum/CURRICULUM_CHANGELOG.md)。

## [Unreleased]

### Prepared — 2026-12-27（Day 002 课程准备）

- 学习者在 `CS-ARCH-001` 短间隔复测归档后明确说“继续学习”，据此准备 Day 002，不提前生成 Day 003～030。
- 建立 `daily/month-01/day-002/` 完整课程材料：`README.md`、`LESSON.md`、`LAB.md`、`EXERCISES.md`、`NOTES.md`、`ASSESSMENT.md`、`SUMMARY.md`、`code/examples/inspect_sizes.c`、`code/examples/README.md`、`code/learner/README.md`、`resources/README.md`；`README.md` 状态 `READY`（课程已准备，学习者尚未开始）。
- 导师在仓库外临时目录预检 `inspect_sizes.c`（macOS 26.5.2 arm64、Apple clang 21.0.0；`-std=c17 -Wall -Wextra -Wpedantic` 编译与运行退出码均 0，无警告）；预检输出仅记录于 LAB 第 6 节，明确不是学习者实验结果；示例成功输出（`CHAR_BIT=8`、各类型 `sizeof`、`0x41`/`0xFF`/`0x1234`/`0xDEADBEEF`/`0x0123456789ABCDEF` 与定宽显示）经导师实际运行确认。
- 建立知识文件 `CS-BIN-001 二进制与十六进制`、`CS-BIN-002 位、字节与数据表示`（初始 `status: prepared`、`mastery: L0`、`masteryEvidence: none`，无学习证据）；同步 `knowledge/INDEX.md`、`knowledge/computer-architecture/README.md`、`daily/INDEX.md`、`CURRENT_STATE.json`（`day-002`/`READY`/`S-004`，`currentDayProgress` 仅 `coursePrepared=true`）、`HANDOFF.md`、`SESSION_LOG.md` S-004、`PROGRESS.md`、`LEARNER_PROFILE.md`、`DAILY_SCHEDULE.md` 状态、`README.md` 导航与 `.gitignore`（Day 002 学习者构建产物忽略规则）。
- 保持 `totalStudyMinutes=120`（Day 002 尚未开始，课程准备不计入学习时长）；`completedDays=["day-001"]`；`CS-ARCH-001` L2 与 2026-12-30 复习安排保持不变。学习者结果区（NOTES A 区、LAB 第 7 节、ASSESSMENT 第 3～6 节、SUMMARY 结果区）均为空白/待填。

### Reviewed — 2026-12-27（`CS-ARCH-001` 短间隔复测完成）

- 学习者完成 `CS-ARCH-001 计算机系统全景` 短间隔复测（原排程 2026-12-27，实际 2026-12-27；计划约 5 分钟，未精确计时，不虚增 `totalStudyMinutes=120`）。
- 真实结果：Q1 输出缓冲/刷新（文件/管道全缓冲、`fflush` 与 `fsync`、`SIGKILL` 异常退出）主答与追问独立正确；Q2 实验验证流程观察时机与“不直接下结论”正确，但确认重编译偏用 `nm`/`otool` 查符号/指令，未直接说明检查时间戳并立即运行同一路径；Q3 `.o` vs executable、构建期 `Undefined symbols`、运行期 `dyld` 符号/库缺失错误与通常 `SIGABRT` 独立正确；Q4 Q1–Q3 轻量抽查（`bl`/`ret`/LR、CPython bytecode/解释器平台关系、`dyld` 运行期绑定）全正确。
- 判定：`CS-ARCH-001` 维持 **L2（首次巩固期）**，不升 L3；整体通过，连续正确 1；下次复习 **2026-12-30**（+3 天，P1）。`ERR-002`、`ERR-007` 转 `RESOLVED`（均与先前独立正确构成两次独立复测）；`ERR-005` 由 `RECURRING` 转 `REVIEW`（1/2 连续独立正确）；`ERR-006` 仍 `REVIEW`；`WK-004`、`WK-005` 仍 `IN_REVIEW`（`WK-005` 剩余证据清单/性能数量级留待后续）。
- 追加 SESSION_LOG S-003，同步 Day 001 README/SUMMARY/ASSESSMENT、知识文件与知识索引、技能矩阵、进度、薄弱点、错题、复习队列、运行状态与交接记录；Day 002～Day 030 仍未生成，等待学习者明确说“继续学习/开始今天的学习”。

### Reviewed — 2026-12-26（`CS-ARCH-001` 首次间隔复习完成）

- 学习者完成 `CS-ARCH-001 计算机系统全景` 首次间隔复习：原排程 2026-12-22，实际 2026-12-23 开始、2026-12-26 完成（跨两日；未单独计时，不虚增 `totalStudyMinutes=120`）。
- 真实结果：Q1 `bl`/`ret`/LR、Q2 链接器 vs 加载器/`dyld`、Q3 CPython/bytecode/JIT/AOT 无提示独立正确；Q4 输出缓冲/刷新初答错误、`fflush` 预测错误后经 `buf.c` 运行期实测纠正，仍漏全缓冲刷新条件；Q5 未定义符号首答误判动态绑定失败为非法内存访问（`SIGSEGV`），纠正后 30 秒短复测正确（`dyld: Symbol not found`、`SIGABRT`）；首次 Q4 实测暴露未确认重编译/观察时机问题（事后无法唯一确定原因）。
- 判定：`CS-ARCH-001` 维持 **L2（首次巩固期）**，不升 L3；下次短间隔复测 **2026-12-27**（因反复错误由 +3 天缩短为 +1 天）。`WK-001/002/003` 转 `RESOLVED`，`WK-004/005` `IN_REVIEW`；`ERR-001/003/004` 转 `RESOLVED`，`ERR-002` 仍 `REVIEW`，`ERR-005` 转 `RECURRING`，新增 `ERR-006`（调试/验证流程 `REVIEW`）与 `ERR-007`（未定义符号/动态绑定失败 `REVIEW`）；错误模式新增 P-002（验证流程不完整）。
- 学习者复习实验源文件 `daily/month-01/day-001/code/learner/buf.c` 保留入库；`buf` 可执行文件、`out.txt` 等运行产物由 `.gitignore` 忽略；真实命令与输出转录于 [Day 001 NOTES](daily/month-01/day-001/NOTES.md) A6 与 [SESSION_LOG](state/SESSION_LOG.md) S-002。
- 同步 Day 001 README/SUMMARY/ASSESSMENT/NOTES、知识文件与知识索引、技能矩阵、进度、薄弱点、错题、复习队列、运行状态、交接记录与 `.gitignore`；Day 002～Day 030 仍未生成，等待 2026-12-27 短间隔复测与学习者确认。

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
- Day 001 已完成，Day 002 已准备（`READY`，学习者尚未开始）；Day 003～Day 030 仅规划，后续按真实进度逐日准备，不批量生成。
- 仅对 `CS-ARCH-001` 有真实评估证据（L2 首次巩固期）；其他领域仍为 `L0（未评估）`，需后续逐领域收集证据，不因开发经验假定掌握。
- 学习总时长为学习者自报估计（“两个多小时”），未精确计时；归档按保守下限 120 分钟记录，不虚构分项分钟。
