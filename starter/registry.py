import shutil
from pathlib import Path
from tempfile import TemporaryDirectory

from harness.contracts import atomic_text, file_hash, read_json, tree_hash, write_json
from harness.llm_client import LLMError
from harness.registry_ops import ReleaseBlocked, smoke, smoke_label, snapshot
from tools import lock as candidate_lock


def _require_compatible(state: dict) -> None:
    if any(type(state[key]) is not int or state[key] != 1 for key in ("state_schema", "trace_schema")):
        raise ReleaseBlocked("Schema state không tương thích")


def _require_smoke(result: dict) -> str:
    if result != {"passed": 3, "total": 3}:
        raise ReleaseBlocked("Snapshot phải qua smoke 3/3")
    return smoke_label(result)


def release(version: str, gate_report: Path, lock: Path, approve: bool) -> dict:
    """Chuẩn bị snapshot đã khóa, kiểm smoke rồi chuyển ACTIVE nguyên tử."""
    if approve is not True or version != "v1":
        raise ReleaseBlocked("Chỉ phát hành v1 khi có phê duyệt tường minh")

    lock = Path(lock)
    root = lock.parent.parent
    registry = root / "versions"
    try:
        locked = candidate_lock.verify(root, lock)
        report = read_json(gate_report)
        if (not isinstance(report, dict) or report.get("decision") != "ACCEPT"
                or type(report.get("exit_code")) is not int or report["exit_code"] != 0
                or report.get("lock_hash") != file_hash(lock)
                or report.get("cand_hash") != locked["cand_hash"]
                or report.get("prereg_hash") != locked["prereg_hash"]):
            raise ReleaseBlocked("Quyết định ACCEPT phải khớp khóa hiện tại")
        if registry.is_symlink() or not registry.is_dir():
            raise ReleaseBlocked("Thư mục registry không hợp lệ")

        candidate = candidate_lock.candidate_path(root, locked["candidate"])
        target = registry / version
        with TemporaryDirectory(prefix=".release-", dir=registry) as folder:
            staged = Path(folder) / version
            shutil.copytree(candidate, staged, symlinks=True)
            if tree_hash(staged) != locked["cand_hash"]:
                raise ReleaseBlocked("Snapshot ứng viên thay đổi khi sao chép")

            state_path = staged / "state.json"
            state = read_json(state_path)
            _require_compatible(state)
            state["memory_sha256"] = file_hash(staged / "memory.jsonl")
            write_json(state_path, state)

            smoke_result = _require_smoke(smoke(staged, root))
            snapshot_hash = tree_hash(staged)
            if not target.exists() and not target.is_symlink():
                try:
                    staged.rename(target)
                except OSError:
                    if not target.exists():
                        raise
            if tree_hash(target) != snapshot_hash:
                raise ReleaseBlocked("Phiên bản v1 đã có snapshot khác")

            write_json(registry / f"{version}.sha256.json", {"snapshot_hash": snapshot_hash})
        atomic_text(registry / "ACTIVE", version + "\n")
    except ReleaseBlocked:
        raise
    except (OSError, ValueError, KeyError, TypeError, LLMError) as exc:
        raise ReleaseBlocked(f"Không thể phát hành snapshot v1. {exc}") from exc

    return {"active": version, "smoke": smoke_result, "snapshot_hash": snapshot_hash}


def rollback(to: str, registry_dir: Path) -> dict:
    """Khôi phục snapshot đích sau khi xác minh checksum và smoke."""
    registry = Path(registry_dir)
    try:
        path, state = snapshot(registry, to)
        _require_compatible(state)
        smoke_result = _require_smoke(smoke(path))
        state_hash = file_hash(path / "state.json")
        active = registry / "ACTIVE"
        if not active.is_file() or active.read_text(encoding="utf-8").strip() != to:
            atomic_text(active, to + "\n")
    except ReleaseBlocked:
        raise
    except (OSError, ValueError, KeyError, TypeError, LLMError) as exc:
        raise ReleaseBlocked(f"Không thể khôi phục phiên bản {to}. {exc}") from exc

    return {"active": to, "smoke": smoke_result, "state_restored": True,
            "state_sha256": state_hash, "memory_sha256": state["memory_sha256"]}
