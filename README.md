# 北海农耕计划 · Project Northfield

> 日有所耕，终有所获。
>
> 深耕技术本质，构建知识体系，持续终身成长。

## 项目简介

北海农耕计划（Project Northfield）是一项长期、系统化、实践驱动的个人计算机科学、软件架构与人工智能专家培养计划。培养周期 24～36 个月，默认每个学习日 60 分钟，教学语言为中文，重要技术术语附英文名称；学习日编号与自然日期分离，支持中断与弹性恢复。

这里不只是课程仓库，也是个人的计算机科学知识库、实验室、工程实践库与终身学习档案。

## 项目理念

- **知识是种子**：从第一性原理理解技术本质，而不是记忆 API。
- **学习是播种**：每日少量、持续、可恢复，不追求短期速成。
- **实践是耕耘**：通过实验、编程、源码研究、系统设计把理解变成能力。
- **复习是灌溉**：以主动回忆和变式应用对抗遗忘。
- **能力是收获**：成功标准是独立理解、实现、验证、设计、研究与持续学习，而不是打卡天数或框架数量。

## 当前状态

> 运行时权威状态见 [state/CURRENT_STATE.json](state/CURRENT_STATE.json)；下表为初始化时的导航摘要。

| 项目 | 当前值 |
| --- | --- |
| 当前阶段 | 阶段一：计算机底层基础（M01） |
| 当前学习日 | [Day 001](daily/month-01/day-001/README.md) — 计算机系统全景：一行代码的旅程 |
| 当前状态 | `READY`（课程已准备，学习者尚未开始） |
| 已完成学习日 | 0 |
| 累计学习时长 | 0 分钟 |
| 最近学习日期 | — |
| 已启动实践项目 | 0（按课程进度创建） |
| Git 远程仓库 | `origin` 已改用 SSH：`git@github.com:Girlkiller/Project-Northfield.git`；首次 Push 已成功，`main` 跟踪 `origin/main`；同步状态以 `python3 tools/northfield.py git-status` 与 [SESSION_LOG.md](state/SESSION_LOG.md) 为准 |

课程准备完成不等于学习完成；只有具备学习者实际完成与考核通过的证据，学习日才会标记为 `COMPLETED`。

## 快速开始

在 OpenCode 中打开本目录，对 AI 导师说：

```text
开始今天的学习
```

或使用其他自然语言指令：“继续学习”“我没听懂”“深入讲解”“从第一性原理讲解”“给我一个实验”“只给我提示”“检查我的代码”“考考我”“复习一下”“查看学习进度”“查看知识地图”“调整学习计划”“今天先到这里”“完成今天的学习”“同步仓库”“恢复北海农耕计划”。

第一次学习请先阅读 [Day 001 学习导航](daily/month-01/day-001/README.md)。初始化完成后的第一步是恢复状态、检查到期复习，然后等待学习者亲自参与诊断、实验与考核。

## 课程导航

| 文件 | 用途 |
| --- | --- |
| [MASTER_PROMPT.md](MASTER_PROMPT.md) | 完整长期主控规范（V1.0），最高规则来源 |
| [AGENTS.md](AGENTS.md) | 跨 AI 工具通用执行规范与恢复流程 |
| [curriculum/ROADMAP.md](curriculum/ROADMAP.md) | 24～36 个月阶段与月度路线 |
| [curriculum/SYLLABUS.md](curriculum/SYLLABUS.md) | 各领域课程大纲与模块 |
| [curriculum/KNOWLEDGE_GRAPH.md](curriculum/KNOWLEDGE_GRAPH.md) | 知识点编号、依赖图与 M01 知识地图 |
| [curriculum/MILESTONES.md](curriculum/MILESTONES.md) | 阶段门与月度里程碑的验收证据 |
| [curriculum/READING_LIST.md](curriculum/READING_LIST.md) | 官方文档、课程、论文与源码索引 |
| [curriculum/DAILY_SCHEDULE.md](curriculum/DAILY_SCHEDULE.md) | 前 30 个学习日详细计划与第一周框架 |
| [curriculum/CURRICULUM_CHANGELOG.md](curriculum/CURRICULUM_CHANGELOG.md) | 课程调整记录（保留真实历史） |
| [CHANGELOG.md](CHANGELOG.md) | 项目级变更记录 |

## 学习日导航

- [每日课程索引](daily/INDEX.md)
- [Day 001：计算机系统全景](daily/month-01/day-001/README.md) — `COMPLETED`
- [Day 002：二进制、十六进制与数据表示](daily/month-01/day-002/README.md) — `READY`（课程已准备，学习者尚未开始）
- Day 003～Day 030 已规划，尚未生成课程目录；按实际进度逐日准备，不提前批量生成。

## 知识库导航

入口：[knowledge/INDEX.md](knowledge/INDEX.md)

知识库按 19 个领域组织：数学、计算理论、计算机组成、操作系统、数据结构、算法、编程语言、编译原理、计算机网络、并发、数据库、分布式系统、软件架构、安全、性能、机器学习、深度学习、大语言模型、AI Agent。

当前已建立的知识点：`CS-ARCH-001 计算机系统全景`（[查看](knowledge/computer-architecture/CS-ARCH-001-computer-system-overview.md)，掌握等级 `L2 / 首次巩固期`）；`CS-BIN-001 二进制与十六进制` 与 `CS-BIN-002 位、字节与数据表示`（[查看领域入口](knowledge/computer-architecture/README.md)，课程已准备，初始 `L0 / 尚未学习 / 无证据`）。后续知识点在对应学习日正式准备时按 [知识点模板](templates/KNOWLEDGE_POINT.md) 建立（初始 `L0 / 未评估`），学习与考核后只依据真实证据更新，不批量创建空占位。

## 实践项目导航

入口：[projects/INDEX.md](projects/INDEX.md) — 覆盖底层系统、数据结构与语言、网络与数据库、分布式系统、AI 实验与综合工程六类实验室。项目目录在实际启动时创建，不预建空壳；首个项目 `Mini CPU` 对应 Day 029～030。

## 学习档案导航

| 文件 | 用途 |
| --- | --- |
| [profile/LEARNER_PROFILE.md](profile/LEARNER_PROFILE.md) | 学习者背景、偏好、约束与环境 |
| [profile/SKILL_MATRIX.md](profile/SKILL_MATRIX.md) | 领域能力矩阵与证据化等级 |
| [profile/PROGRESS.md](profile/PROGRESS.md) | 阶段、学习日、时长与项目进度 |
| [profile/WEAKNESSES.md](profile/WEAKNESSES.md) | 薄弱知识点与补救安排 |
| [profile/MISTAKES.md](profile/MISTAKES.md) | 错题、错误模式与变式复测 |
| [profile/REVIEW_QUEUE.md](profile/REVIEW_QUEUE.md) | 间隔复习队列（1/3/7/14/30/90/180 天） |
| [assessments/README.md](assessments/README.md) | 考核体系与证据标准 |
| [assessments/baseline/DIAGNOSTIC_PLAN.md](assessments/baseline/DIAGNOSTIC_PLAN.md) | 初始能力诊断方案（轻量、分散在前几个学习日） |
| [reviews/README.md](reviews/README.md) | 周/月/年复盘机制 |
| [research/README.md](research/README.md) | 论文、源码研究与技术报告规范 |

## 状态恢复与协作

- 运行时状态：[state/CURRENT_STATE.json](state/CURRENT_STATE.json)
- 交接入口：[state/HANDOFF.md](state/HANDOFF.md)
- 会话日志：[state/SESSION_LOG.md](state/SESSION_LOG.md)
- 助手脚本：[tools/README.md](tools/README.md)
- 模板目录：[templates/](templates/)（`templates/day/` 存放每日课程模板）
- Agent 角色：[Mentor](.opencode/agents/mentor.md)、[Teacher](.opencode/agents/teacher.md)、[Lab Assistant](.opencode/agents/lab-assistant.md)、[Examiner](.opencode/agents/examiner.md)、[Architect](.opencode/agents/architect.md)、[Researcher](.opencode/agents/researcher.md)

## 常用学习命令

在项目根目录运行（只依赖 Python 3 标准库）：

```bash
# 健康检查：状态、学习日完整性、知识编号、相对链接、到期复习提示
python3 tools/northfield.py check

# 学习进度摘要
python3 tools/northfield.py progress

# 查看到期复习任务
python3 tools/northfield.py review

# 查看 Git 分支、工作区、最近提交与远程同步状态
python3 tools/northfield.py git-status

# 为下一个学习日创建结构脚手架（只生成模板，不代替课程编写）
python3 tools/northfield.py new-day --title "二进制与十六进制" --topic "位值、进制转换与十六进制表示"
```

Day 001 实验命令见 [LAB.md](daily/month-01/day-001/LAB.md)。日常 Git 流程遵循 [AGENTS.md](AGENTS.md) 第 8 节：只暂存相关文件、不盲目 `git add .`、不强制推送。

## 目录结构

```text
Northfield/
├── README.md / AGENTS.md / MASTER_PROMPT.md / CHANGELOG.md / .gitignore
├── curriculum/      # 长期路线、大纲、知识图谱、里程碑、阅读清单、30 日计划
├── profile/         # 学习者档案、技能矩阵、进度、薄弱点、错题、复习队列
├── daily/           # 每日课程；month-XX/day-XXX 全局唯一连续编号
├── knowledge/       # 按领域沉淀的长期知识库
├── projects/        # 实践项目索引；项目启动时创建目录
├── research/        # 论文、源码研究与技术报告规范及成果
├── assessments/     # 基线、周、月、阶段考核记录
├── reviews/         # 周、月、年复盘记录
├── templates/       # 每日课程、知识点、项目、研究、周/月复盘模板
├── tools/           # 轻量学习管理脚本（Python 标准库）
├── state/           # 运行时状态、交接记录、会话日志
└── .opencode/agents # Mentor / Teacher / Lab Assistant / Examiner / Architect / Researcher
```

## 致学习者

这份计划不是需要 AI 尽快做完的开发任务，而是需要长期陪伴、持续维护和**真实学习**的成长计划。你负责思考、动手、犯错、修正与提问；AI 负责规划、教学、实验环境、反馈与档案维护。我们一起从第一性原理出发，慢慢把根扎深。
