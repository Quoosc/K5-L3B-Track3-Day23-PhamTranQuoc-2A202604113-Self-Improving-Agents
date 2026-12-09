import json
from dataclasses import dataclass


class SplitError(ValueError):
    pass


@dataclass
class Cluster:
    key: str
    task_ids: list[str]
    evidence: list[dict]
    hypothesis: str = ""
    split: str = "dev"


def _require_dev(row: dict) -> None:
    if not isinstance(row, dict) or row.get("split") != "dev":
        raise SplitError("Trace phân tích phải thuộc tập dev")


def load_dev_trace(path: str) -> list[dict]:
    """Đọc tệp UTF-8 JSONL tại path, trả danh sách object theo thứ tự tệp.

    Bỏ dòng trắng, tệp rỗng cho danh sách rỗng. Một dòng thiếu split hoặc
    có split khác dev làm hỏng cả lượt đọc và gây SplitError. Tệp thiếu gây
    OSError, JSON lỗi gây ValueError. Ví dụ 2 dòng dev và 1 dòng trắng cho 2 row.

    Xem docs/GUIDE.md § CP1, docs/CONTRACTS.md § Tác vụ và trace.
    """
    rows = []
    with open(path, encoding="utf-8") as stream:
        for line in stream:
            if line.strip():
                row = json.loads(line)
                _require_dev(row)
                rows.append(row)
    return rows


def cluster_failures(rows: list[dict], min_size: int = 3) -> list[Cluster]:
    """Nhận trace dev và kích thước cụm tối thiểu, trả các Cluster tất định.

    Cụm dùng khóa family:tag đầu tiên, chỉ gồm tác vụ trượt, tính task_id
    duy nhất. Evidence lưu tối thiểu 2 event test_result thật dưới dạng
    {task_id, split, event}. hypothesis ban đầu rỗng. Loại cụm nhỏ hoặc
    thiếu evidence. Từ chối split khác dev bằng SplitError và min_size < 1
    bằng ValueError. Ví dụ 3 tác vụ cùng họ và tag đủ evidence tạo 1 cụm
    với min_size=3, còn 2 tác vụ tạo 0 cụm.

    Xem docs/GUIDE.md § CP1, docs/CONTRACTS.md § Hàm học viên.
    """
    if type(min_size) is not int or min_size < 1:
        raise ValueError("Kích thước cụm tối thiểu phải là số nguyên dương")

    groups = {}
    for row in rows:
        _require_dev(row)
        tags = row.get("failed_tags", [])
        if row["passed"] or not tags:
            continue
        key = f"{row['family']}:{tags[0]}"
        events = groups.setdefault(key, {}).setdefault(row["task_id"], [])
        for event in row.get("events", []):
            if isinstance(event, dict) and event.get("type") == "test_result" and event not in events:
                events.append(event)

    clusters = []
    for key, tasks in sorted(groups.items()):
        task_ids = sorted(tasks)
        if len(task_ids) < min_size:
            continue
        evidence = [{"task_id": task_id, "split": "dev", "event": event}
                    for task_id in task_ids for event in tasks[task_id]]
        if len(evidence) >= 2:
            clusters.append(Cluster(key, task_ids, evidence))
    return clusters
