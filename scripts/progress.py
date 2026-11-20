"""Quản lý tiến độ thực tế — chỉ một nguồn trạng thái tại tracking/state.json.

Sử dụng: python scripts/progress.py --help
Không cần thư viện ngoài, không cần truy cập mạng.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from datetime import datetime
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
ROADMAP_FILE = ROOT / "tracking" / "roadmap.json"
STATE_FILE = ROOT / "tracking" / "state.json"
BOARD_FILE = ROOT / "TIEN_DO.md"
VALID_STATUSES = {"todo", "doing", "blocked", "done"}
STATUS_VI = {"todo": "Chưa làm", "doing": "Đang làm", "blocked": "Bị chặn", "done": "Đã hoàn thành"}


class ProgressError(Exception):
    """Lỗi có ý nghĩa đối với người sử dụng CLI."""


def now() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as stream:
        return json.load(stream)


def tasks_by_id(roadmap: dict[str, Any]) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for milestone in roadmap["milestones"]:
        for task in milestone["tasks"]:
            key = task["id"]
            if key in result:
                raise ProgressError(f"ID công việc bị trùng: {key}")
            result[key] = task
    return result


def validate_roadmap(roadmap: dict[str, Any]) -> dict[str, dict[str, Any]]:
    index = tasks_by_id(roadmap)
    milestone_ids: set[str] = set()
    for milestone in roadmap["milestones"]:
        mid = milestone["id"]
        if mid in milestone_ids:
            raise ProgressError(f"ID mốc trùng: {mid}")
        milestone_ids.add(mid)
        if not milestone.get("gate"):
            raise ProgressError(f"{mid}: chưa có cổng nghiệm thu")
    for key, task in index.items():
        for dep in task["depends"]:
            if dep not in index:
                raise ProgressError(f"{key}: phụ thuộc không tồn tại: {dep}")
            if dep == key:
                raise ProgressError(f"{key}: không thể phụ thuộc vào chính mình")
        if not task.get("accept", "").strip():
            raise ProgressError(f"{key}: chưa có tiêu chí nghiệm thu")
        if not task.get("output", "").strip():
            raise ProgressError(f"{key}: chưa có đầu ra")
        for artifact in task.get("artifacts", []):
            path = (ROOT / artifact).resolve()
            if not path.is_relative_to(ROOT.resolve()):
                raise ProgressError(f"{key}: đường dẫn đầu ra ngoài dự án: {artifact}")

    visiting: set[str] = set()
    visited: set[str] = set()

    def walk(key: str) -> None:
        if key in visiting:
            raise ProgressError(f"Phụ thuộc vòng tại {key}")
        if key in visited:
            return
        visiting.add(key)
        for dep in index[key]["depends"]:
            walk(dep)
        visiting.remove(key)
        visited.add(key)

    for key in index:
        walk(key)
    return index


def get_status(state: dict[str, Any], task_id: str) -> str:
    return state.get("tasks", {}).get(task_id, {}).get("status", "todo")


def missing_deps(task: dict[str, Any], state: dict[str, Any]) -> list[str]:
    return [dep for dep in task["depends"] if get_status(state, dep) != "done"]


def missing_artifacts(task: dict[str, Any], root: Path = ROOT) -> list[str]:
    return [artifact for artifact in task.get("artifacts", []) if not (root / artifact).exists()]


def validate_state(index: dict[str, dict[str, Any]], state: dict[str, Any], roadmap: dict[str, Any] | None = None) -> None:
    active = []
    for task_id, info in state.get("tasks", {}).items():
        if task_id not in index:
            raise ProgressError(f"Trạng thái có task không tồn tại: {task_id}")
        status = info.get("status", "todo")
        if status not in VALID_STATUSES:
            raise ProgressError(f"Trạng thái không hợp lệ: {task_id}: {status}")
        if status == "doing":
            active.append(task_id)
        if status == "done":
            if not info.get("evidence", "").strip():
                raise ProgressError(f"{task_id}: đã xong nhưng không có bằng chứng")
            if missing_deps(index[task_id], state):
                raise ProgressError(f"{task_id}: đã xong nhưng prerequisite chưa xong")
    if len(active) > 1:
        raise ProgressError("Có hơn một task đang làm; hãy hoàn thành hoặc block trước khi đổi việc: " + ", ".join(active))
    if roadmap is not None:
        milestone_index = {m["id"]: m for m in roadmap["milestones"]}
        for mid, info in state.get("milestones", {}).items():
            if mid not in milestone_index:
                raise ProgressError(f"Không tồn tại mốc nghiệm thu {mid}")
            if not info.get("evidence", "").strip():
                raise ProgressError(f"{mid}: đã nghiệm thu nhưng thiếu biên bản")
            undone = [t["id"] for t in milestone_index[mid]["tasks"] if get_status(state, t["id"]) != "done"]
            if undone:
                raise ProgressError(f"{mid}: đã nghiệm thu nhưng còn task chưa xong: {', '.join(undone)}")


def assert_can_start(task_id: str, index: dict[str, dict[str, Any]], state: dict[str, Any]) -> None:
    if task_id not in index:
        raise ProgressError(f"Không tìm thấy task: {task_id}")
    status = get_status(state, task_id)
    if status == "done":
        raise ProgressError(f"{task_id} đã hoàn thành; không làm lại! Xem lệnh show hoặc reopen có lý do.")
    if status == "doing":
        raise ProgressError(f"{task_id} đã đang làm; tiếp tục task hiện tại thay vì bắt đầu lại.")
    if status == "blocked":
        raise ProgressError(f"{task_id} đang bị chặn; chỉ resume khi nguyên nhân đã được giải quyết.")
    busy = [k for k in index if get_status(state, k) == "doing"]
    if busy:
        raise ProgressError(f"Đang thực hiện {busy[0]}; hãy hoàn thành hoặc block trước khi chuyển việc.")
    deps = missing_deps(index[task_id], state)
    if deps:
        raise ProgressError(f"{task_id} chưa thể bắt đầu; chờ: {', '.join(deps)}")


def assert_can_complete(task_id: str, index: dict[str, dict[str, Any]], state: dict[str, Any], evidence: str, root: Path = ROOT) -> None:
    if task_id not in index:
        raise ProgressError(f"Không tìm thấy task: {task_id}")
    if get_status(state, task_id) != "doing":
        raise ProgressError(f"{task_id} cần ở trạng thái đang làm trước khi đánh dấu hoàn thành")
    if len(evidence.strip()) < 15:
        raise ProgressError("Cần mô tả bằng chứng cụ thể (lệnh kiểm thử + kết quả, tối thiểu 15 ký tự)")
    deps = missing_deps(index[task_id], state)
    if deps:
        raise ProgressError(f"{task_id} còn phụ thuộc chưa xong: {', '.join(deps)}")
    artifacts = missing_artifacts(index[task_id], root=root)
    if artifacts:
        raise ProgressError(f"{task_id} thiếu sản phẩm bắt buộc: {', '.join(artifacts)}")


def assert_can_seal(mid: str, roadmap: dict[str, Any], state: dict[str, Any], evidence: str) -> None:
    milestone_index = {m["id"]: m for m in roadmap["milestones"]}
    if mid not in milestone_index:
        raise ProgressError(f"Không có mốc {mid}")
    if mid in state.get("milestones", {}):
        raise ProgressError(f"{mid} đã được nghiệm thu; không lặp biên bản")
    if len(evidence.strip()) < 25:
        raise ProgressError("Biên bản nghiệm thu phải có bằng chứng cụ thể (ít nhất 25 ký tự)")
    pending = [t["id"] for t in milestone_index[mid]["tasks"] if get_status(state, t["id"]) != "done"]
    if pending:
        raise ProgressError(f"{mid} chưa đủ cổng nghiệm thu, còn task: {', '.join(pending)}")


def atomic_write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_path = tempfile.mkstemp(prefix=f".{path.name}.", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(text)
        os.replace(temp_path, path)
    finally:
        if os.path.exists(temp_path):
            os.unlink(temp_path)


def task_line(task: dict[str, Any], info: dict[str, Any]) -> list[str]:
    status = info.get("status", "todo")
    checkbox = "x" if status == "done" else " "
    title = task["title"]
    header = f"- [{checkbox}] **{task['id']} — {title}** · {STATUS_VI[status]} · Phụ trách: {task['lead']}"
    lines = [header, f"  - **Bàn giao:** {task['output']}", f"  - **Nghiệm thu:** {task['accept']}"]
    if task["depends"]:
        lines.append("  - **Điều kiện trước:** " + ", ".join(task["depends"]))
    if status == "done":
        lines.append(f"  - **Bằng chứng ({info.get('at', 'không rõ ngày')}):** {info.get('evidence', '')}")
    elif status == "blocked":
        lines.append(f"  - **Lý do bị chặn:** {info.get('reason', 'chưa ghi')}")
    return lines


def render_board(roadmap: dict[str, Any], state: dict[str, Any]) -> str:
    index = tasks_by_id(roadmap)
    finished = sum(get_status(state, key) == "done" for key in index)
    active = [key for key in index if get_status(state, key) == "doing"]
    gates_passed = len(state.get("milestones", {}))
    lines = [
        "# TIẾN ĐỘ NCKH NHÓM 10",
        "",
        "> BẢNG TỰ ĐỘNG SINH từ `tracking/roadmap.json` và `tracking/state.json`. KHÔNG sửa trực tiếp file này.",
        "> Mỗi lượt làm việc: đọc file này, đọc `git status`, chọn task chưa xong, làm đủ + kiểm thử + cập nhật bằng chứng.",
        "",
        f"**Hoàn thành: {finished}/{len(index)} đầu việc ({finished * 100 // len(index)}% theo số việc, KHÔNG phải khối lượng).** "
        + (f"**Đang làm: {', '.join(active)}.**" if active else "**Chưa có task đang làm.**"),
        f"**Mốc bàn giao được xác nhận: {gates_passed}/{len(roadmap['milestones'])}.** Mốc chỉ đạt sau khi hoàn tất mọi task và có xác nhận nghiệm thu riêng.",
        "",
        "| Mốc | Thời gian | Kết quả | Đầu việc | Cổng nghiệm thu |",
        "|---|---|---|---|---|",
    ]
    for milestone in roadmap["milestones"]:
        group = milestone["tasks"]
        done = sum(get_status(state, task["id"]) == "done" for task in group)
        sealed = milestone["id"] in state.get("milestones", {})
        gate_status = "Đã xác nhận" if sealed else ("Chờ xác nhận" if done == len(group) else "Chưa đạt")
        lines.append(f"| {milestone['id']} — {milestone['title']} | {milestone['month']} | {milestone['exit']} | **{done}/{len(group)}** | {gate_status} |")
    lines += [
        "",
        "## Quy tắc chống lặp và nghiệm thu",
        "",
        "1. Task `done` không được tự làm lại; muốn làm lại phải ghi lý do `reopen` và không được ảnh hưởng task phụ thuộc đã xong.",
        "2. Chỉ đánh dấu `done` khi đủ tiêu chí, đã kiểm thử, có bằng chứng và đường dẫn sản phẩm.",
        "3. Chỉ có tối đa 1 task `doing` để tránh mở nhiều đầu việc rồi bỏ dở. Gộp các chỉnh sửa cần thiết để giao một chức năng hoàn chỉnh.",
        "4. Chưa được coi đề cương đã phê duyệt. M2-01 phụ thuộc phản hồi thật của GVHD ở M0-06.",
        "5. Tuyệt đối không triển khai Winnowing / k-gram / truy vết Git của đề tài Nhóm 23.",
        "6. Trước khi công bố một mốc xong, kiểm tra cổng nghiệm thu rồi xác nhận riêng kèm biên bản.",
        "",
        "## Danh sách công việc và điều kiện hoàn thành",
        "",
    ]
    for milestone in roadmap["milestones"]:
        lines += [f"### {milestone['id']} — {milestone['title']} ({milestone['month']})", "", f"**Điều kiện bàn giao mốc:** {milestone['exit']}", ""]
        lines += ["**Cổng nghiệm thu:**"] + [f"- {check}" for check in milestone["gate"]] + [""]
        if milestone["id"] in state.get("milestones", {}):
            lines.append(f"**Đã xác nhận mốc:** {state['milestones'][milestone['id']]['evidence']}")
            lines.append("")
        for task in milestone["tasks"]:
            lines.extend(task_line(task, state.get("tasks", {}).get(task["id"], {})))
        lines.append("")
    lines += [
        "## Lệnh sử dụng", "",
        "```powershell",
        "python scripts/progress.py status",
        "python scripts/progress.py next",
        "python scripts/progress.py gate",
        "python scripts/progress.py show M0-05",
        "python scripts/progress.py start M0-05",
        "# Sau khi hoàn thành sản phẩm và kiểm thử:",
        'python scripts/progress.py done M0-05 --evidence "Đã viết đặc tả ba quy tắc và rà soát ví dụ/ngoại lệ"',
        '# Khi mọi task trong M0 hoàn thành, xác nhận mốc kèm biên bản:',
        'python scripts/progress.py seal M0 --evidence "Đã kiểm tra và nghiệm thu toàn bộ điều kiện M0"',
        "```", "",
        "**Quy trình thao tác:** `docs/QUY_TRINH_BAN_GIAO.md`. **Bản kế hoạch cho máy:** `tracking/roadmap.json`.", "",
    ]
    return "\n".join(lines)


def save_state_and_board(roadmap: dict[str, Any], state: dict[str, Any]) -> None:
    validate_state(tasks_by_id(roadmap), state, roadmap)
    atomic_write(STATE_FILE, json.dumps(state, ensure_ascii=False, indent=2) + "\n")
    atomic_write(BOARD_FILE, render_board(roadmap, state))


def log_event(state: dict[str, Any], task_id: str, event: str, **details: str) -> None:
    record = {"task": task_id, "event": event, "date": now()}
    record.update(details)
    state.setdefault("history", []).append(record)


def make_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Quản lý tiến độ NCKH Nhóm 10; lưu trạng thái qua các phiên làm việc.")
    subs = parser.add_subparsers(dest="command", required=True)
    for name, description in [("status", "Tổng quan tiến độ"), ("next", "Việc tiếp theo có thể bắt đầu"),
                              ("check", "Kiểm tra tính toàn vẹn tracker"), ("sync", "Tạo lại TIEN_DO.md"),
                              ("gate", "Xem cổng nghiệm thu của từng mốc")]:
        subs.add_parser(name, help=description)
    seal = subs.add_parser("seal", help="Xác nhận cả mốc khi các task đã xong")
    seal.add_argument("milestone_id")
    seal.add_argument("--evidence", required=True, help="Biên bản nghiệm thu và kết quả kiểm thử")
    show = subs.add_parser("show", help="Xem chi tiết một task")
    show.add_argument("task_id")
    start = subs.add_parser("start", help="Bắt đầu task chưa hoàn thành và đã đủ dependency")
    start.add_argument("task_id")
    done = subs.add_parser("done", help="Đánh dấu task đã nghiệm thu có bằng chứng")
    done.add_argument("task_id")
    done.add_argument("--evidence", required=True, help="Kết quả kiểm thử/kiểm chứng thật")
    block = subs.add_parser("block", help="Ghi nhận task đang bị chặn")
    block.add_argument("task_id")
    block.add_argument("--reason", required=True)
    resume = subs.add_parser("resume", help="Tiếp tục task bị chặn sau khi xử lý nguyên nhân")
    resume.add_argument("task_id")
    reopen = subs.add_parser("reopen", help="Mở lại task đã làm, chỉ khi có lý do và chưa có task downstream done")
    reopen.add_argument("task_id")
    reopen.add_argument("--reason", required=True)
    return parser


def run_command(args: argparse.Namespace, roadmap: dict[str, Any], state: dict[str, Any], index: dict[str, dict[str, Any]]) -> None:
    cmd = args.command
    milestone_index = {m["id"]: m for m in roadmap["milestones"]}
    if cmd == "check":
        missing = [(key, missing_artifacts(index[key])) for key in index if get_status(state, key) == "done"]
        missing = [(key, paths) for key, paths in missing if paths]
        if missing:
            raise ProgressError("Sản phẩm của task đã hoàn thành không còn: " + "; ".join(f"{key}: {', '.join(paths)}" for key, paths in missing))
        if not BOARD_FILE.exists() or BOARD_FILE.read_text(encoding="utf-8") != render_board(roadmap, state):
            raise ProgressError("TIEN_DO.md không đồng bộ với state/roadmap; chạy: python scripts/progress.py sync")
        print(f"OK: {len(index)} tasks, không trùng ID/phụ thuộc vòng, bằng chứng và sản phẩm đã hoàn thành còn tồn tại.")
        return
    if cmd == "sync":
        atomic_write(BOARD_FILE, render_board(roadmap, state))
        print(f"Đã đồng bộ {BOARD_FILE}")
        return
    if cmd == "status":
        done = sum(get_status(state, key) == "done" for key in index)
        print(f"NHÓM 10: {done}/{len(index)} task hoàn thành ({done * 100 // len(index)}% theo SỐ VIỆC, không phải khối lượng)")
        print(f"MỐC NGHIỆM THU: {len(state.get('milestones', {}))}/{len(roadmap['milestones'])}")
        for group in roadmap["milestones"]:
            gdone = sum(get_status(state, t["id"]) == "done" for t in group["tasks"])
            print(f"  {group['id']} ({group['month']}): {gdone}/{len(group['tasks'])} — {group['title']}")
        active = [key for key in index if get_status(state, key) == "doing"]
        print("ĐANG LÀM:", ", ".join(active) if active else "Không có — xem 'next'")
        blocked = [key for key in index if get_status(state, key) == "blocked"]
        if blocked:
            print("BỊ CHẶN:", ", ".join(blocked))
        return
    if cmd == "gate":
        for m in roadmap["milestones"]:
            mid = m["id"]
            pending = [t["id"] for t in m["tasks"] if get_status(state, t["id"]) != "done"]
            sealed = mid in state.get("milestones", {})
            print(f"{mid}: {'ĐÃ NGHIỆM THU' if sealed else 'CHỜ NGHIỆM THU'} — thiếu {len(pending)} task: {', '.join(pending) if pending else 'không'}")
            for criterion in m["gate"]:
                print(f"  - {criterion}")
        return
    if cmd == "seal":
        mid = args.milestone_id
        assert_can_seal(mid, roadmap, state, args.evidence)
        state.setdefault("milestones", {})[mid] = {"at": now(), "evidence": args.evidence.strip()}
        log_event(state, mid, "milestone_sealed", evidence=args.evidence.strip())
        save_state_and_board(roadmap, state)
        print(f"Đã xác nhận cổng nghiệm thu {mid} và cập nhật TIEN_DO.md")
        return
    if cmd == "next":
        active = [key for key in index if get_status(state, key) == "doing"]
        if active:
            print("Tiếp tục task đang làm thay vì mở đầu việc mới:")
            for key in active:
                print(f"  {key}: {index[key]['title']}")
            return
        available = [task for task in index.values() if get_status(state, task["id"]) == "todo" and not missing_deps(task, state)]
        if not available:
            print("Không có task mới sẵn sàng. Xem các task bị chặn hoặc trạng thái đã hoàn thành.")
            return
        print("TASK CÓ THỂ BẮT ĐẦU (thứ tự ưu tiên theo roadmap):")
        for task in available[:10]:
            print(f"  {task['id']}: {task['title']} — Bàn giao: {task['output']}")
        return
    task_id = args.task_id
    if task_id not in index:
        raise ProgressError(f"Không có task {task_id}. Chạy 'status' và 'next'.")
    task = index[task_id]
    info = state.setdefault("tasks", {}).get(task_id, {})
    status = get_status(state, task_id)
    if cmd == "show":
        print(f"{task_id}: {task['title']} — {STATUS_VI[status]}")
        print(f"Phụ trách: {task['lead']}\nĐầu ra: {task['output']}\nNghiệm thu: {task['accept']}")
        print("Phụ thuộc:", ", ".join(task["depends"]) or "Không")
        print("Sản phẩm:", ", ".join(task["artifacts"]) or "Không")
        if info.get("evidence"):
            print("Bằng chứng:", info["evidence"])
        if info.get("reason"):
            print("Bị chặn:", info["reason"])
        return
    if cmd == "start":
        assert_can_start(task_id, index, state)
        state["tasks"][task_id] = {"status": "doing", "at": now()}
        log_event(state, task_id, "started")
    elif cmd == "done":
        assert_can_complete(task_id, index, state, args.evidence)
        state["tasks"][task_id] = {"status": "done", "at": now(), "evidence": args.evidence.strip()}
        log_event(state, task_id, "completed", evidence=args.evidence.strip())
    elif cmd == "block":
        if status == "done":
            raise ProgressError(f"{task_id} đã xong, không thể block")
        if len(args.reason.strip()) < 8:
            raise ProgressError("Lý do block cần rõ ràng (tối thiểu 8 ký tự)")
        if status not in {"doing", "blocked"}:
            raise ProgressError("Hãy start một task trước khi block")
        state["tasks"][task_id] = {"status": "blocked", "at": now(), "reason": args.reason.strip()}
        log_event(state, task_id, "blocked", reason=args.reason.strip())
    elif cmd == "resume":
        if status != "blocked":
            raise ProgressError(f"{task_id} không ở trạng thái bị chặn")
        busy = [key for key in index if get_status(state, key) == "doing"]
        if busy:
            raise ProgressError(f"Còn task đang làm: {', '.join(busy)}")
        deps = missing_deps(task, state)
        if deps:
            raise ProgressError(f"Chưa thể resume; chờ: {', '.join(deps)}")
        state["tasks"][task_id] = {"status": "doing", "at": now()}
        log_event(state, task_id, "resumed")
    elif cmd == "reopen":
        if status != "done":
            raise ProgressError("Chỉ được reopen task đã hoàn thành")
        sealed = [m["id"] for m in roadmap["milestones"] if task_id in [t["id"] for t in m["tasks"]] and m["id"] in state.get("milestones", {})]
        if sealed:
            raise ProgressError(f"Task thuộc mốc đã nghiệm thu {', '.join(sealed)}; tạo task sửa lỗi mới, không xóa kết quả cổng")
        if len(args.reason.strip()) < 8:
            raise ProgressError("Lý do reopen cần rõ ràng (tối thiểu 8 ký tự)")
        downstream = [k for k, t in index.items() if task_id in t["depends"] and get_status(state, k) == "done"]
        if downstream:
            raise ProgressError(f"Không mở lại được vì đã có task phụ thuộc hoàn thành: {', '.join(downstream)}. Tạo task sửa lỗi mới thay vì mất lịch sử.")
        prev = state["tasks"][task_id]
        log_event(state, task_id, "reopened", reason=args.reason.strip(), previous_evidence=prev.get("evidence", ""))
        state["tasks"].pop(task_id)
    else:
        raise ProgressError(f"Lệnh không hỗ trợ: {cmd}")
    save_state_and_board(roadmap, state)
    print(f"{task_id}: {STATUS_VI[get_status(state, task_id)]}. Đã cập nhật state.json + TIEN_DO.md")


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
            sys.stderr.reconfigure(encoding="utf-8")
        except (OSError, ValueError, AttributeError):
            pass
    args = make_parser().parse_args(argv)
    try:
        roadmap = load_json(ROADMAP_FILE)
        state = load_json(STATE_FILE)
        index = validate_roadmap(roadmap)
        validate_state(index, state, roadmap)
        run_command(args, roadmap, state, index)
    except (ProgressError, OSError, json.JSONDecodeError) as exc:
        print(f"LỖI: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
