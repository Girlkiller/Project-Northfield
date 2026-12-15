# Changelog

本文件记录项目层面的重要变更；课程内容与顺序调整另见 [curriculum/CURRICULUM_CHANGELOG.md](curriculum/CURRICULUM_CHANGELOG.md)。

## [Unreleased]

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

- Git 远程仓库由学习者提供地址后已配置为 `origin`（<https://github.com/Girlkiller/Project-Northfield>）；本地初始提交已完成，但首次 Push 因本机缺少 GitHub HTTPS 凭据失败（`could not read Username`），待学习者在已认证环境执行 `git push -u origin main`，详见 `state/SESSION_LOG.md`。
- 仅准备 Day 001；Day 002～030 为计划，后续按实际进度生成。
- 所有学习者能力项均为未评估状态，尚无学习成果记录。
