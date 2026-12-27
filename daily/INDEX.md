# 每日课程索引（DAILY INDEX）

> 最近更新：2026-12-27（`CS-ARCH-001` 短间隔复测完成）｜ 已准备学习日：1｜ 已完成学习日：**1**｜ 下一学习日 Day 002 为计划、尚未生成
>
> 编号规则：学习日编号全局唯一、连续、稳定，与自然日期分离；每周统一 7 个学习日，每月统一 30 个学习日，学习日所在月份 `month = floor((day - 1) / 30) + 1`。未学习的日子不增加编号、不标完成。`READY` 只表示课程已准备；`COMPLETED` 必须有学习者实际完成与考核通过的证据。

## 1. 当前学习日

- [Day 001 · 计算机系统全景：一行代码的旅程](month-01/day-001/README.md) — 状态 `COMPLETED`（2026-12-21 归档；核心题经补强与复测通过，`CS-ARCH-001` L2 首次巩固期）。
- 对应知识点：`CS-ARCH-001`｜实际学习日期：2026-12-16、12-18、12-20、12-21（跨 4 个日期分次完成）｜实际耗时：学习者自报累计“两个多小时”，未精确计时；归档按保守下限 120 分钟记录。
- 下一步：首次间隔复习已于 2026-12-23～26 完成（原排程 2026-12-22；Q1–Q3 独立正确，Q4 缓冲/刷新需补强，Q5 纠错后短复测正确）；2026-12-27 短间隔复测完成（Q1/Q3/Q4 独立正确，Q2 部分精确；`ERR-002`/`ERR-007` 转 `RESOLVED`，`ERR-005` 1/2 连续正确，`ERR-006` 仍 `REVIEW`；维持 L2，下次复习 **2026-12-30**）；等学习者明确说“继续学习”后准备 Day 002《二进制、十六进制与数据表示》（当前 `PLANNED`，尚无目录）。

## 2. 学习月导航

| 学习月 | 主题 | 已准备学习日 | 已完成学习日 | 计划入口 |
| --- | --- | --- | --- | --- |
| [month-01](../curriculum/DAILY_SCHEDULE.md) | M01 — 数据表示与 CPU 基础（Day 001～030） | 1（Day 001） | 1 | [DAILY_SCHEDULE.md](../curriculum/DAILY_SCHEDULE.md) M01 部分 |
| month-02 起 | 后续学习月 | 0 | 0 | [ROADMAP.md](../curriculum/ROADMAP.md) |

> 后续学习月的目录在对应学习日实际准备时创建，不预建空目录。

## 3. 全部已建立学习日

| 学习日 | 主题 | 核心知识点 | 状态 | 实际学习日期 | 真实耗时 | 考核/掌握摘要 |
| --- | --- | --- | --- | --- | --- | --- |
| [Day 001](month-01/day-001/README.md) | 计算机系统全景：一行代码的旅程 | `CS-ARCH-001` | `COMPLETED` | 2026-12-16、12-18、12-20、12-21；首次间隔复习 2026-12-23～26；短间隔复测 2026-12-27 | 约 120+ 分钟（自报“两个多小时”，未精确计时；保守下限 120 分钟；复习未单独计时） | C1/C2/C3 经补强与变式/短复测通过，C4 形成性完成；LAB 步骤1～5完成（可选6未执行）；`CS-ARCH-001` **L2** 首次巩固期；2026-12-27 短间隔复测整体通过（Q1/Q3/Q4 独立正确，Q2 部分精确；ERR-002/007 `RESOLVED`，ERR-005 `REVIEW` 1/2，ERR-006 `REVIEW`）；下次复习 2026-12-30（ERR-005、ERR-006、WK-005） |

## 4. 周 / 月复盘与考核入口

- 周复盘与周考核：M01 的 Day 007 / 014 / 021 / 028 为复盘与考核/补强日；文件将在真实发生时创建（`reviews/weekly/WEEK-XXX.md`、`assessments/weekly/WEEK-XXX.md`），当前无记录。
- 月复盘与月考核：Day 030 为 M01 月度验收与 Mini CPU 验收；真实发生时创建 `reviews/monthly/M01.md`、`assessments/monthly/M01.md`，当前无记录。
- 机制说明：[reviews/README.md](../reviews/README.md)、[assessments/README.md](../assessments/README.md)。

## 5. 已规划但尚未生成的学习日（M01，`PLANNED`）

> 以下为计划摘要，**没有课程目录**，不是已完成课程。按学习者真实进度逐日准备；若初始诊断显示需要补强或拆分，Mentor 将调整并在 [CURRICULUM_CHANGELOG.md](../curriculum/CURRICULUM_CHANGELOG.md) 记录。完整目标、知识点与实践说明见 [DAILY_SCHEDULE.md](../curriculum/DAILY_SCHEDULE.md)。

| 学习日 | 主题（计划） | 核心知识点（计划） | 状态 |
| --- | --- | --- | --- |
| Day 002 | 二进制、十六进制与数据表示 | `CS-BIN-001`、`CS-BIN-002` | `PLANNED` |
| Day 003 | 有符号整数与补码 | `CS-BIN-003` | `PLANNED` |
| Day 004 | 整数溢出 | `CS-BIN-004` | `PLANNED` |
| Day 005 | 浮点数与 IEEE 754 | `CS-BIN-005` | `PLANNED` |
| Day 006 | 位运算 | `CS-BIN-006` | `PLANNED` |
| Day 007 | 第一周复盘与周考核 | 复盘 `CS-ARCH-001`、`CS-BIN-001`～`006` | `PLANNED` |
| Day 008 | 布尔代数 | `CS-LOGIC-001` | `PLANNED` |
| Day 009 | 逻辑门 | `CS-LOGIC-002` | `PLANNED` |
| Day 010 | 组合逻辑 | `CS-LOGIC-003` | `PLANNED` |
| Day 011 | 加法器 | `CS-LOGIC-004` | `PLANNED` |
| Day 012 | 时序逻辑 | `CS-LOGIC-005` | `PLANNED` |
| Day 013 | 寄存器 | `CS-CPU-001` | `PLANNED` |
| Day 014 | 第二周复盘与考核 | 复盘 `CS-LOGIC-001`～`005`、`CS-CPU-001` | `PLANNED` |
| Day 015 | 内存与地址 | `CS-MEM-001` | `PLANNED` |
| Day 016 | 字节序 | `CS-MEM-002` | `PLANNED` |
| Day 017 | 指针 | `LANG-PTR-001` | `PLANNED` |
| Day 018 | 内存布局 | `CS-MEM-003` | `PLANNED` |
| Day 019 | 栈与堆 | `CS-MEM-004` | `PLANNED` |
| Day 020 | CPU 基本组成与 ALU | `CS-CPU-002`、`CS-CPU-003` | `PLANNED` |
| Day 021 | 第三周复盘与考核 | 复盘 `CS-MEM-001`～`004`、`LANG-PTR-001`、`CS-CPU-002/003` | `PLANNED` |
| Day 022 | 程序计数器与指令集架构 | `CS-CPU-004`、`CS-CPU-005` | `PLANNED` |
| Day 023 | 汇编语言 | `CS-CPU-006` | `PLANNED` |
| Day 024 | 指令执行周期 | `CS-CPU-007` | `PLANNED` |
| Day 025 | 函数调用 | `CS-CPU-008` | `PLANNED` |
| Day 026 | 调用栈 | `CS-CPU-009` | `PLANNED` |
| Day 027 | 高速缓存 Cache 与 CPU-内存交互 | `CS-MEM-005`、`CS-MEM-006` | `PLANNED` |
| Day 028 | 第四周复盘与 Mini CPU 设计 | 复盘 `CS-CPU-004`～`009`、`CS-MEM-005/006` | `PLANNED` |
| Day 029 | Mini CPU 综合实验（实现） | `CS-CPU-010` | `PLANNED` |
| Day 030 | Mini CPU 验收与 M01 月度考核 | `CS-CPU-010` 及 M01 累计 | `PLANNED` |

## 6. 从任意学习日恢复的步骤

1. 查看 [state/CURRENT_STATE.json](../state/CURRENT_STATE.json) 与 [state/HANDOFF.md](../state/HANDOFF.md) 确认当前位置、状态与断点。
2. 阅读当前学习日的 `README.md`（及已有 NOTES/LAB/ASSESSMENT/SUMMARY），确认上次结束位置与待办。
3. 查看 [profile/REVIEW_QUEUE.md](../profile/REVIEW_QUEUE.md) 是否有着到期复习任务（会先做少量主动回忆）。
4. 学习者说“继续学习”时，从断点继续，不重复生成已完成内容、不重新初始化、不更改稳定编号。
