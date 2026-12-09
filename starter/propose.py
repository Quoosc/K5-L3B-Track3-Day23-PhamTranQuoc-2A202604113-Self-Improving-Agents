import json
import shutil
from dataclasses import asdict
from pathlib import Path

from harness.contracts import atomic_text, canonical, tree_hash
from harness.proposals import Proposal, parse_proposal, write_candidate_record


def _summarize_event(item: dict) -> dict:
    if item.get("split", "dev") != "dev":
        raise ValueError("Evidence của proposer phải thuộc tập dev")
    event = item["event"]
    fields = {"suite": str, "passed": bool, "attempt": int}
    summary = {key: event[key] for key, kind in fields.items() if type(event.get(key)) is kind}
    tags = event.get("failed_tags")
    if isinstance(tags, list):
        summary["failed_tags"] = [tag for tag in tags if isinstance(tag, str)]
    return summary


def build_reflection_prompt(clusters: list[dict], config_dir: Path, max_cards: int = 3) -> list[dict]:
    """Tóm tắt tối đa ba cụm dev cùng phần cấu hình mà agent đọc."""
    if any(cluster.get("split") != "dev" for cluster in clusters):
        raise ValueError("Proposer chỉ nhận cụm dev")

    root = Path(config_dir)
    paths = [root / "system_prompt.md", root / "memory.jsonl", *sorted(root.glob("skills/*.md"))]
    config = {}
    for path in paths:
        if path.is_symlink() or not path.resolve().is_relative_to(root.resolve()):
            raise ValueError("Đường dẫn cấu hình không hợp lệ")
        if path.is_file():
            config[path.relative_to(root).as_posix()] = path.read_text(encoding="utf-8")

    cards = [
        {"key": cluster["key"], "count": len(cluster["task_ids"]),
         "events": [_summarize_event(item) for item in cluster["evidence"]]}
        for cluster in clusters[:max(0, min(3, max_cards))]
    ]
    return [
        {"role": "system", "content": "Propose one configuration change from the dev evidence. "
                                      "Return one JSON object with change_type, target_file, content, "
                                      "target_cluster, hypothesis, predicted_delta_pp, and "
                                      "predicted_token_change_pct."},
        {"role": "user", "content": canonical({"split": "dev", "cards": cards, "config": config})},
    ]


def make_candidate(proposal: Proposal, base_dir: Path, out_dir: Path) -> Path:
    """Sao chép snapshot và ghi đúng một thay đổi, kèm diff và metadata."""
    proposal = parse_proposal(canonical(asdict(proposal)))
    base_dir, out_dir = Path(base_dir), Path(out_dir)
    if out_dir.exists() or out_dir.is_symlink() or out_dir.resolve().is_relative_to(base_dir.resolve()):
        raise ValueError("Cần thư mục ứng viên mới bên ngoài snapshot gốc")
    tree_hash(base_dir)  # Xác minh snapshot và từ chối symlink trước khi sao chép.

    original = base_dir / proposal.target_file
    if proposal.change_type == "add_skill" and original.exists():
        raise ValueError("Skill đã tồn tại")
    before = original.read_bytes().decode("utf-8") if original.is_file() else ""
    after = proposal.content.replace("\r\n", "\n")
    if proposal.change_type == "add_memory":
        lines = after.strip().splitlines()
        for line in lines:
            canonical(json.loads(line))  # Từ chối NaN và Infinity trong object.
        separator = "\n" if before and not before.endswith("\n") else ""
        after = before + separator + "\n".join(lines) + "\n"
    if after == before.replace("\r\n", "\n"):
        raise ValueError("Đề xuất không thay đổi nội dung")

    try:
        out_dir.mkdir(parents=True)
    except FileExistsError as exc:
        raise ValueError("Thư mục ứng viên đã tồn tại") from exc
    try:
        shutil.copytree(base_dir, out_dir, dirs_exist_ok=True)
        atomic_text(out_dir / proposal.target_file, after)
        write_candidate_record(out_dir, proposal, before, after)
    except (OSError, ValueError):
        shutil.rmtree(out_dir)
        raise
    return out_dir
