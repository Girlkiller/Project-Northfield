# 学习辅助工具（TOOLS）

> 最近更新：2026-12-15（初始化）｜ 脚本：[northfield.py](northfield.py) ｜ 只依赖 Python 3 标准库（本机为 Python 3.13.2）。保持简单、可读、跨平台，不做过度工程化。

## 命令

所有命令在项目根目录运行：

```bash
python3 tools/northfield.py check
python3 tools/northfield.py progress
python3 tools/northfield.py review
python3 tools/northfield.py git-status
python3 tools/northfield.py new-day --title "二进制与十六进制" --topic "位值、进制转换与十六进制表示"
python3 tools/northfield.py --help
```

| 命令 | 作用 | 不会做什么 |
| --- | --- | --- |
| `check` | 校验 `CURRENT_STATE.json` 必填字段与状态合法性、状态与学习日状态一致性、学习日目录连续性与文件完整性、知识文件 frontmatter/编号唯一性/领域目录、全仓 Markdown 相对链接、到期复习提示 | 不判断学习质量、不修改文件、不联网检查外部 URL、不解析复杂 YAML（仅简单 `key: value` frontmatter）、不扫描 `templates/` 中的占位模板 |
| `progress` | 打印当前阶段/学习日/状态、完成数、累计时长、待办/薄弱/到期复习/阻塞与下一步 | 不计算或编造学习时长；只读状态文件与真实目录 |
| `review` | 从 `profile/REVIEW_QUEUE.md` 的“活动队列”读取 `状态=待复习` 且 `下次复习 <= 今天` 的行 | 不自动调整间隔、不把未到期内容改日期；间隔与结果由导师依据真实复习记录更新 |
| `git-status` | 显示分支、远程、上游、最近提交与 `git status --short --branch` | 不自动 commit/push，不修改远程配置 |
| `new-day` | 自动取下一个连续学习日编号，在对应 `daily/month-XX/day-XXX/` 复制 `templates/day/` 生成脚手架，并创建 `code/examples/`、`code/learner/`、`resources/` 的说明文件 | 不编写课程正文、不更新状态/索引、不标记任何学习完成。脚手架内容仍是模板，必须由导师按真实课程补全并通过 `check` |

## 约定

- 学习月换算：`month = floor((day - 1) / 30) + 1`，例如 Day 030 在 `month-01`，Day 031 在 `month-02`。
- `REVIEW_QUEUE.md` 活动队列列顺序固定：`状态 | 知识编号 | 知识名称 | 来源学习日 | 当前等级 | 最近复习 | 下次复习 | 连续正确 | 遗忘次数 | 优先级`；状态用 `待复习` / `暂缓` / `已掌握`，日期用 ISO `YYYY-MM-DD`。
- 知识文件 frontmatter 必须含：`id`、`title`、`englishTitle`、`domain`、`status`、`mastery`、`masteryEvidence`、`lastReviewed`、`nextReview`；`domain` 必须与所在目录名一致；`mastery` 取 `L0`～`L4`。
- 学习日 README 必须含“当前状态：`STATUS`”，状态取自 `NOT_STARTED`、`READY`、`IN_PROGRESS`、`PAUSED`、`PENDING_ASSESSMENT`、`NEEDS_REVIEW`、`COMPLETED`。
- 状态与证据冲突时先查真实记录与 Git 历史，不为了通过检查而改状态。

## 限制与后续

- 脚本是学习辅助，不是学习管理系统产品；无需数据库、Web 服务或第三方依赖。
- 外部链接不在 `check` 中断言可访问（需要联网且站点可能限流）；引用时人工核对并记录查阅日期。
- 运行 `new-day` 后，记得手工补全课程、更新 `daily/INDEX.md`、`state/` 与 `profile/`，再运行 `check`。
- 如果未来新增校验需求，优先扩展本脚本的纯函数并保持对学习者历史记录只读。
