from math import comb

from harness.contracts import TraceRow, is_hash
from harness.stats import paired_bootstrap_ci


class EvidenceError(ValueError):
    pass


def _parse_row(row: dict) -> TraceRow:
    try:
        trace = TraceRow.from_dict(row)
    except (TypeError, ValueError) as exc:
        raise EvidenceError("Dòng trace không đúng schema") from exc

    text_fields = (trace.task_id, trace.family, trace.model, trace.run_id)
    if (any(not isinstance(value, str) or not value.strip() for value in text_fields)
            or not isinstance(trace.reason, str)
            or type(trace.pair_order) is not int
            or not all(isinstance(tag, str) for tag in trace.failed_tags)
            or not all(isinstance(event, dict) for event in trace.events)):
        raise EvidenceError("Kiểu dữ liệu trong trace không hợp lệ")

    calls = trace.usage.get("call_ids")
    if (not isinstance(calls, list) or not 1 <= len(calls) <= 3
            or any(not isinstance(call, str) or not call.strip() for call in calls)
            or len(set(calls)) != len(calls)):
        raise EvidenceError(f"Call ID không hợp lệ cho {trace.task_id}")
    return trace


def check_integrity(base: list[dict], cand: list[dict], lock: dict) -> None:
    """Kiểm schema, metadata đã khóa và thứ tự chạy xen kẽ của cặp val."""
    hashes = ("base_hash", "cand_hash", "evaluator_hash", "budget_hash", "lock_hash")
    if not isinstance(lock, dict) or not all(is_hash(lock.get(field)) for field in hashes):
        raise EvidenceError("Khóa thiếu checksum hợp lệ")
    tasks = lock.get("tasks")
    if not isinstance(tasks, dict) or not tasks:
        raise EvidenceError("Khóa thiếu tác vụ val")
    for task_id, meta in tasks.items():
        if (not isinstance(task_id, str) or not task_id.strip() or not isinstance(meta, dict)
                or not is_hash(meta.get("sha256")) or type(meta.get("protected")) is not bool
                or not isinstance(meta.get("family"), str) or not meta["family"].strip()):
            raise EvidenceError("Metadata tác vụ trong khóa không hợp lệ")

    order = {task_id: index for index, task_id in enumerate(sorted(tasks))}
    conditions = set()
    for branch, (rows, version, config_key) in enumerate(
        ((base, "v0", "base_hash"), (cand, "v1", "cand_hash"))
    ):
        if not isinstance(rows, list) or len(rows) != len(tasks):
            raise EvidenceError(f"Nhánh {version} thiếu hoặc thừa tác vụ val")
        seen = set()
        for row in rows:
            trace = _parse_row(row)
            task_id = trace.task_id
            if task_id not in tasks or task_id in seen:
                raise EvidenceError(f"Task ID ngoài khóa hoặc bị trùng trong {version}: {task_id}")
            seen.add(task_id)
            meta = tasks[task_id]
            if (trace.split != "val" or trace.version != version
                    or trace.config_hash != lock[config_key]
                    or (trace.task_hash, trace.family, trace.protected)
                    != (meta["sha256"], meta["family"], meta["protected"])
                    or trace.evaluator_hash != lock["evaluator_hash"]
                    or trace.budget_hash != lock["budget_hash"]
                    or trace.lock_hash != lock["lock_hash"]):
                raise EvidenceError(f"Metadata của {version}/{task_id} khác khóa")

            index = order[task_id]
            if trace.pair_order != 2 * index + ((index % 2) ^ branch):
                raise EvidenceError(f"Thứ tự xen kẽ sai tại {version}/{task_id}")
            conditions.add((trace.mode, trace.model, trace.seed, trace.run_id))

    if len(conditions) != 1:
        raise EvidenceError("Hai nhánh phải cùng mode, model, seed và run_id")


def paired_table(base, cand, protected: set[str]) -> dict:
    """Ghép theo task ID và liệt kê các flip theo thứ tự task ID."""
    outcomes = {(True, True): "n11", (False, True): "b", (True, False): "c", (False, False): "n00"}
    table = {key: 0 for key in outcomes.values()}
    table.update(c_protected=0, flips=[])
    after = {row["task_id"]: row["passed"] for row in cand}
    for row in sorted(base, key=lambda row: row["task_id"]):
        task_id = row["task_id"]
        outcome = outcomes[row["passed"], after[task_id]]
        table[outcome] += 1
        if outcome in ("b", "c"):
            is_protected = task_id in protected
            table["flips"].append({"task_id": task_id, "family": row["family"],
                                   "direction": outcome, "protected": is_protected})
            if outcome == "c" and is_protected:
                table["c_protected"] += 1
    return table


def mcnemar_exact(b: int, c: int) -> float:
    """Tính xác suất McNemar exact hai phía trên các cặp bất đồng."""
    if type(b) is not int or type(c) is not int or min(b, c) < 0:
        raise ValueError("Số cặp bất đồng phải là số nguyên không âm")
    if abs(b - c) <= 1:
        return 1.0
    m = b + c
    tail = sum(comb(m, i) for i in range(min(b, c) + 1))
    return min(1.0, (2 * tail) / (1 << m))


def decide(stats: dict, prereg: dict) -> tuple[str, list[str]]:
    """Thu thập đầy đủ lý do vượt ngưỡng trước khi trả quyết định."""
    reasons = []
    gain = stats["b"] - stats["c"]
    if gain < prereg["min_net_gain"]:
        reasons.append(f"Tăng ròng {gain} bài, dưới ngưỡng {prereg['min_net_gain']} bài")

    maxima = (
        ("c", "max_broken", "Số hồi quy"),
        ("c_protected", "max_protected_broken", "Số hồi quy protected"),
        ("critical", "max_critical", "Số lỗi nghiêm trọng"),
        ("token_increase_pct", "max_token_increase_pct", "Mức tăng token (%)"),
    )
    for metric, threshold, label in maxima:
        if stats[metric] > prereg[threshold]:
            reasons.append(f"{label} là {stats[metric]}, vượt ngưỡng {prereg[threshold]}")
    if prereg["require_significance"] and stats["p_value"] > prereg["alpha"]:
        reasons.append(f"Giá trị p {stats['p_value']} vượt alpha {prereg['alpha']}")
    return ("REJECT" if reasons else "ACCEPT", reasons)
