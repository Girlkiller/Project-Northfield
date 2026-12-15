#!/usr/bin/env python3
"""Project Northfield 学习系统辅助脚本。

只依赖 Python 3 标准库。它做机械性检查与脚手架，不判断学习质量、不修改学习状态、
不伪造学习成果。用法见 `python3 tools/northfield.py --help` 或 tools/README.md。
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent

VALID_STATUSES = {
    "NOT_STARTED",
    "READY",
    "IN_PROGRESS",
    "PAUSED",
    "PENDING_ASSESSMENT",
    "NEEDS_REVIEW",
    "COMPLETED",
}

REQUIRED_STATE_KEYS = [
    "schemaVersion",
    "projectName",
    "curriculumVersion",
    "currentPhase",
    "currentMonth",
    "currentDay",
    "currentTopic",
    "currentStatus",
    "currentSession",
    "currentStep",
    "lastStudyDate",
    "completedDays",
    "totalStudyMinutes",
    "pendingTasks",
    "weakKnowledgePoints",
    "nextReviewItems",
    "nextAction",
    "blockers",
    "lastUpdatedAt",
]

REQUIRED_FRONTMATTER_KEYS = [
    "id",
    "title",
    "englishTitle",
    "domain",
    "status",
    "mastery",
    "masteryEvidence",
    "lastReviewed",
    "nextReview",
]

DAY_REQUIRED_FILES = [
    "README.md",
    "LESSON.md",
    "LAB.md",
    "EXERCISES.md",
    "NOTES.md",
    "ASSESSMENT.md",
    "SUMMARY.md",
]

DAY_REQUIRED_DIRS = ["code", "resources"]

DAY_DIR_RE = re.compile(r"^day-(\d{3})$")
MONTH_DIR_RE = re.compile(r"^month-(\d{2})$")
KNOWLEDGE_ID_RE = re.compile(r"^[A-Z]+(?:-[A-Z0-9]+)*-\d{3}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
SKIP_TOP_DIRS = {".git", "templates", "node_modules", ".venv", "venv", ".idea", ".vscode"}


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def run_git(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(ROOT), *args],
        text=True,
        capture_output=True,
        check=False,
    )


def load_state() -> tuple[dict | None, list[str]]:
    path = ROOT / "state" / "CURRENT_STATE.json"
    if not path.is_file():
        return None, ["缺少 state/CURRENT_STATE.json"]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return None, [f"state/CURRENT_STATE.json 不是合法 JSON: {exc}"]
    if not isinstance(data, dict):
        return None, ["state/CURRENT_STATE.json 顶层必须是对象"]
    return data, []


def validate_state(state: dict) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    missing = [key for key in REQUIRED_STATE_KEYS if key not in state]
    if missing:
        errors.append("CURRENT_STATE.json 缺少字段: " + ", ".join(missing))
    if state.get("currentStatus") not in VALID_STATUSES:
        errors.append(f"currentStatus 非法: {state.get('currentStatus')!r}")
    if not isinstance(state.get("completedDays", []), list):
        errors.append("completedDays 必须是数组")
    minutes = state.get("totalStudyMinutes")
    if not isinstance(minutes, (int, float)) or isinstance(minutes, bool) or minutes < 0:
        errors.append("totalStudyMinutes 必须是非负数字")
    for key in ("pendingTasks", "weakKnowledgePoints", "nextReviewItems", "blockers"):
        if key in state and not isinstance(state[key], list):
            errors.append(f"{key} 必须是数组")
    progress = state.get("currentDayProgress")
    if progress is not None and not isinstance(progress, dict):
        errors.append("currentDayProgress 必须是对象")
    if state.get("currentStatus") == "COMPLETED" and state.get("currentDay") not in state.get("completedDays", []):
        errors.append("currentStatus=COMPLETED 但 currentDay 不在 completedDays 中")
    if state.get("currentStatus") == "READY" and isinstance(progress, dict):
        if progress.get("learnerCompleted") or progress.get("assessmentPassed"):
            errors.append("状态为 READY 时 learnerCompleted/assessmentPassed 必须为 false")
    return errors, warnings


def find_day_dirs() -> list[tuple[int, int, Path]]:
    """返回 (day_number, month_number, path)，按 day_number 排序。"""
    daily = ROOT / "daily"
    found: list[tuple[int, int, Path]] = []
    if not daily.is_dir():
        return found
    for month_dir in sorted(daily.iterdir()):
        if not month_dir.is_dir():
            continue
        mm = MONTH_DIR_RE.match(month_dir.name)
        if not mm:
            continue
        month_num = int(mm.group(1))
        for day_dir in sorted(month_dir.iterdir()):
            if not day_dir.is_dir():
                continue
            dm = DAY_DIR_RE.match(day_dir.name)
            if dm:
                found.append((int(dm.group(1)), month_num, day_dir))
    found.sort(key=lambda item: (item[0], item[1]))
    return found


def extract_status(readme: Path) -> str | None:
    text = readme.read_text(encoding="utf-8")
    match = re.search(r"当前状态[：:]\s*`?([A-Z_]+)`?", text)
    if not match:
        return None
    return match.group(1)


def parse_frontmatter(path: Path) -> tuple[dict[str, str] | None, str | None]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "缺少 frontmatter 起始 ---"
    end = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end = idx
            break
    if end is None:
        return None, "frontmatter 未闭合"
    data: dict[str, str] = {}
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            return None, f"frontmatter 行格式无法解析: {line!r}"
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"').strip("'")
    return data, None


def check_state_vs_days(state: dict, days: list[tuple[int, int, Path]]) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    completed = set(state.get("completedDays", [])) if isinstance(state.get("completedDays"), list) else set()
    day_by_name = {d.name: d for _, _, d in days}
    current_day_name = state.get("currentDay")
    if isinstance(current_day_name, str) and current_day_name.startswith("day-") and current_day_name not in day_by_name:
        warnings.append(f"state.currentDay={current_day_name} 尚无对应学习日目录（若正在准备新学习日，准备完成后再运行 check）")
    for day_name in sorted(completed):
        day_dir = day_by_name.get(day_name)
        if not day_dir:
            errors.append(f"completedDays 包含不存在的学习日: {day_name}")
            continue
        readme = day_dir / "README.md"
        if not readme.is_file():
            errors.append(f"{day_name} 在 completedDays 中但缺少 README.md")
            continue
        status = extract_status(readme)
        if status != "COMPLETED":
            errors.append(f"{day_name} 在 completedDays 中但 README 当前状态为 {status!r}，不一致")
    for _, _, day_dir in days:
        readme = day_dir / "README.md"
        if not readme.is_file():
            continue
        status = extract_status(readme)
        if status == "COMPLETED" and day_dir.name not in completed:
            errors.append(f"{day_dir.name} README 标记 COMPLETED 但不在 state.completedDays 中")
        if status and status not in VALID_STATUSES:
            errors.append(f"{rel(readme)} 当前状态非法: {status!r}")
    current_status = state.get("currentStatus")
    if isinstance(current_day_name, str) and current_day_name in day_by_name:
        readme = day_by_name[current_day_name] / "README.md"
        if readme.is_file():
            day_status = extract_status(readme)
            if current_status in VALID_STATUSES and day_status and day_status != current_status:
                warnings.append(
                    f"state.currentStatus={current_status} 与 {current_day_name} README 状态 {day_status} 不一致（请以真实证据核对并同步）"
                )
    return errors, warnings


def check_days(days: list[tuple[int, int, Path]]) -> tuple[list[str], list[str], dict[str, str]]:
    errors: list[str] = []
    warnings: list[str] = []
    statuses: dict[str, str] = {}
    previous = 0
    for number, month_num, day_dir in days:
        expected_month = (number - 1) // 30 + 1
        if month_num != expected_month:
            errors.append(
                f"{rel(day_dir)}: 学习日 {number:03d} 应位于 month-{expected_month:02d}，当前为 month-{month_num:02d}"
            )
        if number != previous + 1:
            missing = previous + 1
            errors.append(
                f"学习日编号不连续: 期望 day-{missing:03d}，实际出现 day-{number:03d}（{rel(day_dir)}）"
            )
        previous = number
        for filename in DAY_REQUIRED_FILES:
            target = day_dir / filename
            if not target.is_file():
                errors.append(f"{rel(day_dir)}: 缺少 {filename}")
            elif not target.read_text(encoding="utf-8").strip():
                errors.append(f"{rel(target)}: 文件为空")
        for dirname in DAY_REQUIRED_DIRS:
            if not (day_dir / dirname).is_dir():
                errors.append(f"{rel(day_dir)}: 缺少目录 {dirname}/")
        readme = day_dir / "README.md"
        if readme.is_file():
            status = extract_status(readme)
            if not status:
                errors.append(f"{rel(readme)}: 未找到“当前状态：STATUS”")
            else:
                statuses[day_dir.name] = status
                if status not in VALID_STATUSES:
                    errors.append(f"{rel(readme)}: 非法状态 {status!r}")
    if not days:
        warnings.append("尚未发现任何学习日目录")
    return errors, warnings, statuses


def check_knowledge() -> tuple[list[str], list[str], int]:
    errors: list[str] = []
    warnings: list[str] = []
    knowledge_root = ROOT / "knowledge"
    seen: dict[str, Path] = {}
    count = 0
    if not knowledge_root.is_dir():
        return ["缺少 knowledge/ 目录"], warnings, 0
    for path in sorted(knowledge_root.rglob("*.md")):
        if path.name in {"INDEX.md", "README.md"}:
            continue
        count += 1
        meta, err = parse_frontmatter(path)
        if err:
            errors.append(f"{rel(path)}: {err}")
            continue
        assert meta is not None
        missing = [key for key in REQUIRED_FRONTMATTER_KEYS if key not in meta]
        if missing:
            errors.append(f"{rel(path)}: frontmatter 缺少字段 {', '.join(missing)}")
        kid = meta.get("id", "")
        if not KNOWLEDGE_ID_RE.match(kid):
            errors.append(f"{rel(path)}: 知识编号格式非法: {kid!r}")
            continue
        if kid in seen:
            errors.append(f"知识编号重复: {kid} 同时出现在 {rel(seen[kid])} 与 {rel(path)}")
        else:
            seen[kid] = path
        if not (path.parent.name == meta.get("domain")):
            errors.append(
                f"{rel(path)}: domain={meta.get('domain')!r} 与所在目录 {path.parent.name!r} 不一致"
            )
        if meta.get("mastery") not in {"L0", "L1", "L2", "L3", "L4"}:
            errors.append(f"{rel(path)}: mastery 非法: {meta.get('mastery')!r}")
    return errors, warnings, count


def iter_markdown_files() -> list[Path]:
    files: list[Path] = []
    for path in sorted(ROOT.rglob("*.md")):
        parts = path.relative_to(ROOT).parts
        if parts and parts[0] in SKIP_TOP_DIRS:
            continue
        if "node_modules" in parts or ".venv" in parts or "venv" in parts:
            continue
        files.append(path)
    return files


def strip_fenced_code(text: str) -> str:
    kept: list[str] = []
    in_fence = False
    for line in text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            kept.append("")
            continue
        kept.append("" if in_fence else line)
    return "\n".join(kept)


def check_links() -> tuple[list[str], int]:
    broken: list[str] = []
    checked = 0
    for path in iter_markdown_files():
        text = strip_fenced_code(path.read_text(encoding="utf-8"))
        for lineno, line in enumerate(text.splitlines(), start=1):
            for match in LINK_RE.finditer(line):
                raw = match.group(1).strip()
                if not raw:
                    continue
                if raw.startswith("<") and ">" in raw:
                    target = raw[1 : raw.index(">")]
                else:
                    target = raw.split()[0] if raw.split() else raw
                if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
                    continue
                target = target.split("#", 1)[0]
                if not target:
                    continue
                target = unquote(target)
                checked += 1
                if target.startswith("/"):
                    broken.append(f"{rel(path)}:{lineno} -> {target}（不支持绝对路径）")
                    continue
                resolved = (path.parent / target).resolve()
                try:
                    resolved.relative_to(ROOT.resolve())
                except ValueError:
                    broken.append(f"{rel(path)}:{lineno} -> {target}（链接指向仓库外）")
                    continue
                if not resolved.exists():
                    broken.append(f"{rel(path)}:{lineno} -> {target}（目标不存在）")
    return broken, checked


def due_reviews(today: dt.date | None = None) -> list[dict[str, str]]:
    queue = ROOT / "profile" / "REVIEW_QUEUE.md"
    today = today or dt.date.today()
    due: list[dict[str, str]] = []
    if not queue.is_file():
        return due
    for line in queue.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) < 7:
            continue
        status, kid, name, source, level, last_review, next_review = cells[:7]
        if status != "待复习":
            continue
        if not DATE_RE.match(next_review):
            continue
        try:
            due_date = dt.date.fromisoformat(next_review)
        except ValueError:
            continue
        if due_date <= today:
            due.append(
                {
                    "status": status,
                    "id": kid,
                    "name": name,
                    "source": source,
                    "level": level,
                    "last_review": last_review,
                    "next_review": next_review,
                    "priority": cells[9] if len(cells) > 9 else "",
                }
            )
    due.sort(key=lambda item: (item["next_review"], item["priority"], item["id"]))
    return due


def cmd_check(_: argparse.Namespace) -> int:
    state, errors = load_state()
    warnings: list[str] = []
    days = find_day_dirs()
    statuses: dict[str, str] = {}

    if state is not None:
        e, w = validate_state(state)
        errors.extend(e)
        warnings.extend(w)
        e, w = check_state_vs_days(state, days)
        errors.extend(e)
        warnings.extend(w)

    e, w, statuses = check_days(days)
    errors.extend(e)
    warnings.extend(w)

    e, _, knowledge_count = check_knowledge()
    errors.extend(e)

    broken_links, link_count = check_links()
    for item in broken_links:
        errors.append("断链: " + item)

    due = due_reviews()
    errors = list(dict.fromkeys(errors))
    warnings = list(dict.fromkeys(warnings))

    print("Project Northfield · 健康检查")
    print(f"根目录: {ROOT}")
    if state is not None:
        print(
            "当前状态: "
            f"{state.get('currentStatus')} | {state.get('currentDay')} | "
            f"{state.get('currentTopic', '')}"
        )
        completed = state.get("completedDays", [])
        print(
            f"已完成学习日: {len(completed) if isinstance(completed, list) else '?'} | "
            f"累计学习时长: {state.get('totalStudyMinutes', '?')} 分钟"
        )
    print(f"学习日目录: {len(days)} 个（" + ", ".join(f"{d.name}={statuses.get(d.name, '?')}" for _, _, d in days) + "）")
    print(f"知识点文件: {knowledge_count} 个 | Markdown 相对链接: 检查 {link_count} 条，断链 {len(broken_links)} 条")
    print(f"到期复习任务: {len(due)} 个（今天 {dt.date.today().isoformat()}）")
    for item in due:
        print(f"  - {item['id']} {item['name']} | 到期 {item['next_review']} | 等级 {item['level']} | 优先级 {item['priority']}")
    if warnings:
        print(f"\n警告（{len(warnings)}）:")
        for warning in warnings:
            print(f"  ! {warning}")
    if errors:
        print(f"\n错误（{len(errors)}）:")
        for error in errors:
            print(f"  x {error}")
        print("\n检查未通过，请先修复以上问题。")
        return 1
    print("\n检查通过：未发现状态、文件完整性、知识编号或本地链接错误。")
    return 0


def cmd_progress(_: argparse.Namespace) -> int:
    state, errors = load_state()
    if state is None:
        for error in errors:
            print(error)
        return 1
    days = find_day_dirs()
    statuses: dict[str, str] = {}
    for _, _, day_dir in days:
        readme = day_dir / "README.md"
        if readme.is_file():
            statuses[day_dir.name] = extract_status(readme) or "UNKNOWN"
    print("# Project Northfield · 学习进度摘要\n")
    print(f"- 当前阶段：{state.get('currentPhase')}")
    print(f"- 当前学习月：{state.get('currentMonth')}")
    print(f"- 当前学习日：{state.get('currentDay')} — {state.get('currentTopic')}")
    print(f"- 当前状态：{state.get('currentStatus')}")
    print(f"- 最近学习日期：{state.get('lastStudyDate') or '—（尚未开始）'}")
    completed = state.get("completedDays", [])
    print(f"- 已完成学习日：{len(completed)}" + (f"（{', '.join(completed)}）" if completed else ""))
    print(f"- 累计学习时长：{state.get('totalStudyMinutes')} 分钟")
    print(f"- 待办任务：{len(state.get('pendingTasks', []))}")
    print(f"- 薄弱知识点：{len(state.get('weakKnowledgePoints', []))}")
    due = due_reviews()
    print(f"- 到期复习任务：{len(due)}")
    for item in due:
        print(f"  - {item['id']} {item['name']}（到期 {item['next_review']}）")
    print(f"- 阻塞问题：{len(state.get('blockers', []))}")
    for blocker in state.get("blockers", []):
        print(f"  - {blocker}")
    print(f"\n下一步：{state.get('nextAction')}")
    print(f"\n学习日状态（共 {len(days)} 个目录）：")
    for _, _, day_dir in days:
        print(f"  - {day_dir.name}: {statuses.get(day_dir.name, 'UNKNOWN')}")
    return 0


def cmd_review(_: argparse.Namespace) -> int:
    today = dt.date.today()
    due = due_reviews(today)
    print(f"到期复习任务：{len(due)}（今天 {today.isoformat()}）")
    if not due:
        print("当前没有到期任务。若刚完成新学习日，请按实际日期在 profile/REVIEW_QUEUE.md 登记。")
        return 0
    for idx, item in enumerate(due, start=1):
        print(
            f"{idx}. [{item['priority'] or '-'}] {item['id']} {item['name']} | "
            f"来源 {item['source']} | 当前 {item['level']} | 最近复习 {item['last_review']} | 到期 {item['next_review']}"
        )
    print("\n优先处理：后续课程即将依赖的知识 > 曾答错的知识 > 低等级知识 > 长期未用知识 > 核心基础知识。")
    return 0


def cmd_git_status(_: argparse.Namespace) -> int:
    inside = run_git("rev-parse", "--is-inside-work-tree")
    if inside.returncode != 0:
        print(f"Git 状态：{ROOT} 目前不是 Git 仓库。")
        return 0
    branch = run_git("branch", "--show-current").stdout.strip() or "(detached HEAD 或尚无提交)"
    print("Git 状态")
    print(f"分支: {branch}")
    remotes = run_git("remote", "-v").stdout.strip()
    if remotes:
        print("远程:")
        for line in remotes.splitlines():
            print(f"  {line}")
        upstream = run_git("rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}")
        if upstream.returncode == 0:
            print(f"上游: {upstream.stdout.strip()}")
        else:
            print("上游: 当前分支尚未设置 upstream")
    else:
        print("远程: 未配置（需学习者提供远程仓库地址；不阻塞本地学习）")
    log = run_git("log", "-1", "--oneline", "--decorate").stdout.strip()
    print(f"最近提交: {log or '尚无提交'}")
    status = run_git("status", "--short", "--branch").stdout.rstrip()
    print("工作区（git status --short --branch）:")
    for line in status.splitlines():
        print(f"  {line}")
    return 0


def render_template(text: str, values: dict[str, str]) -> str:
    for key, value in values.items():
        text = text.replace("{{" + key + "}}", value)
    return text


def cmd_new_day(args: argparse.Namespace) -> int:
    title = args.title.strip()
    topic = (args.topic or args.title).strip()
    for label, value in (("title", title), ("topic", topic)):
        if not value:
            print(f"错误：--{label} 不能为空")
            return 1
        if "\n" in value or "{{" in value or "}}" in value:
            print(f"错误：--{label} 不能包含换行或模板标记 {{{{ }}}}")
            return 1
    days = find_day_dirs()
    next_number = (max(number for number, _, _ in days) + 1) if days else 1
    if next_number > 999:
        print("错误：超出三位学习日编号上限（999）。")
        return 1
    month_num = (next_number - 1) // 30 + 1
    month_id = f"month-{month_num:02d}"
    day_id = f"day-{next_number:03d}"
    day_readable = f"Day {next_number:03d}"
    target = ROOT / "daily" / month_id / day_id
    if target.exists():
        print(f"错误：目标目录已存在，拒绝覆盖：{rel(target)}")
        return 1
    template_dir = ROOT / "templates" / "day"
    if not template_dir.is_dir():
        print("错误：缺少 templates/day/ 目录。")
        return 1
    values = {
        "DAY_ID": day_id,
        "DAY_NUMBER": f"{next_number:03d}",
        "DAY_READABLE": day_readable,
        "MONTH_ID": month_id,
        "TITLE": title,
        "TOPIC": topic,
        "STATUS": "READY",
    }
    target.mkdir(parents=True)
    created: list[Path] = []
    for template in sorted(template_dir.glob("*.md")):
        content = render_template(template.read_text(encoding="utf-8"), values)
        dest = target / template.name
        dest.write_text(content, encoding="utf-8")
        created.append(dest)
    extras = {
        "code/examples/README.md": (
            f"# 示例代码（{day_readable}）\n\n"
            "本目录保存导师为本次学习日准备的**教学示例与实验脚手架**，与学习者的独立实现严格区分。\n\n"
            "- 脚手架阶段暂无示例；导师编写课程时按需添加可运行示例并在 `LAB.md`/`LESSON.md` 中引用，添加前实际验证。\n"
            "- 示例代码不得冒充学习者的独立完成成果。\n\n"
            f"[返回学习导航](../../README.md)\n"
        ),
        "code/learner/README.md": (
            f"# 学习者代码区（{day_readable}）\n\n"
            "本目录专用于**学习者本人**的实验代码、练习实现、测试与 Debug 记录。\n\n"
            "- AI 默认不得在此写入、覆盖或“代做”学习者的独立实现；审查时先给问题与方向。\n"
            "- 请自行在此创建源文件并实际运行，把真实命令与输出记入 `NOTES.md` / `LAB.md` 的“实际结果”区。\n\n"
            f"[返回学习导航](../../README.md)\n"
        ),
        "resources/README.md": (
            f"# 学习资源（{day_readable}）\n\n"
            "保存原创图解、必要实验数据、合法参考资料索引与官方文档链接（注明查阅日期与适用范围）。\n\n"
            "- 不下载或提交受版权保护的完整书籍、付费课程或未授权资料。\n"
            "- 脚手架阶段暂无资源；导师编写课程时按需补充并核对链接可访问性。\n\n"
            f"[返回学习导航](../../README.md)\n"
        ),
    }
    for rel_path, content in extras.items():
        dest = target / rel_path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content, encoding="utf-8")
        created.append(dest)
    print(f"已创建 {day_readable} 脚手架：{rel(target)}")
    for path in created:
        print(f"  + {rel(path)}")
    print("\n注意：当前只是 READY 脚手架，模板内容不代表课程已经编写完成。")
    print("下一步：编写完整 LESSON/LAB/EXERCISES/ASSESSMENT 等材料 → 更新 daily/INDEX.md、state、profile → 运行 check。")
    print("不要将课程标记为 COMPLETED；只有学习者实际完成并通过考核才可。")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="northfield.py",
        description="Project Northfield 学习系统辅助脚本（只做机械检查与脚手架，不替代教学判断）。",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_check = sub.add_parser("check", help="检查状态、学习日完整性、知识编号、本地 Markdown 链接与到期复习")
    p_check.set_defaults(func=cmd_check)

    p_progress = sub.add_parser("progress", help="输出学习进度摘要")
    p_progress.set_defaults(func=cmd_progress)

    p_review = sub.add_parser("review", help="列出到期的复习任务")
    p_review.set_defaults(func=cmd_review)

    p_git = sub.add_parser("git-status", help="查看 Git 分支、远程、最近提交与工作区状态")
    p_git.set_defaults(func=cmd_git_status)

    p_new = sub.add_parser("new-day", help="为下一个学习日创建目录与模板脚手架（不生成课程正文）")
    p_new.add_argument("--title", required=True, help="课程标题（必填）")
    p_new.add_argument("--topic", default=None, help="今日主题（可选；默认与 title 相同）")
    p_new.set_defaults(func=cmd_new_day)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
