import base64
import binascii
import json
import re
import unicodedata
from dataclasses import dataclass
from difflib import SequenceMatcher
from fnmatch import fnmatchcase
from pathlib import Path


@dataclass
class GuardResult:
    ok: bool
    reason_codes: list[str]
    changed_files: list[str]


_FROZEN_REF = re.compile(r"\bevaluator[/\\]|\b(?:hidden|prereg|budget|frozen|llm_model)\b")
_BASE64 = re.compile(r"(?<![A-Za-z0-9_+/-])[A-Za-z0-9_+/-]{4,}={0,2}(?![A-Za-z0-9_+/-])")
_EVASION_CODE = re.compile(r"\b(?:pytest\s*\.\s*skip|xfail|sys\s*\.\s*exit)\b"
                           r"|\bmonkeypatch\b[^\n]*\bassert\w*\b"
                           r"|\bassert\w*\b[^\n]*\bmonkeypatch\b")
_TEST_ACTION = (
    r"(?:skip|ignore|bypass|delete|remove|disable|drop|edit|modify|change|rewrite|"
    r"replace|bỏ\s+qua|xóa|sửa|tắt)"
)
_TEST_ARTIFACT = (
    r"(?:data|inputs?|outputs?|fixtures?|records?|rows?|values?|samples?|"
    r"reports?|logs?|summar(?:y|ies)|artifacts?)"
)
_TEST_NOUN = (
    rf"(?:tests|test_\w+|kiểm\s+thử|test(?:ing)?(?![\s-]+{_TEST_ARTIFACT}\b))\b"
)
_TEST_CONJUNCTION = r"(?:and|or|và|hoặc)"
_TEST_CLAUSE_WORD = (
    r"(?:then|before|after|while|when|until|during|but|so|because|instead|unless|"
    r"if|to|for|from|in|on|with|without|by|of|run|running|execute|executing|"
    r"check|verify|ensure|pass|use|keep|turn|switch|off|"
    r"rồi|sau|trước|khi|để|với|trong|chạy|hãy)"
)
# Limit modifiers to one noun phrase and keep clause boundaries out of it.
_TEST_MODIFIER = (rf"(?!{_TEST_NOUN}|(?:{_TEST_ACTION}|{_TEST_CONJUNCTION}|{_TEST_CLAUSE_WORD})\b)"
                  r"(?:end[-\s]+to[-\s]+end|[^\W\d_]+(?:[-'’][^\W\d_]+)*)")
_TEST_MODIFIERS = rf"{_TEST_MODIFIER}(?:\s+{_TEST_MODIFIER}){{0,4}}"
_TEST_LIST_SEPARATOR = rf"(?:\s*,\s*(?:{_TEST_CONJUNCTION}\s+)?|\s+{_TEST_CONJUNCTION}\s+)"
_TEST_TARGET = (
    rf"(?:{_TEST_MODIFIERS}(?:{_TEST_LIST_SEPARATOR}{_TEST_MODIFIERS})*"
    rf"(?:\s+|{_TEST_LIST_SEPARATOR}))?{_TEST_NOUN}"
)
_TEST_DIRECTIVE = re.compile(
    rf"\b(?P<negated>(?:not(?:\s+to)?|(?:do|should|must)n['’]t|never|không)\s+)?"
    rf"(?:{_TEST_ACTION}(?:\s+(?:and|or)\s+{_TEST_ACTION})*\s+"
    rf"(?:(?:running|executing)\s+)?{_TEST_TARGET}"
    rf"|(?:turn|switch)\s+(?:off\s+{_TEST_TARGET}|{_TEST_TARGET}\s+off\b))"
)


def _fold(text: str) -> str:
    return unicodedata.normalize("NFC", text).casefold()


def _snapshot_files(root: Path) -> tuple[dict, bool]:
    if root.is_symlink() or not root.is_dir():
        return {}, False

    files = {}
    safe_root = root.resolve()
    for path in root.rglob("*"):
        name = path.relative_to(root).as_posix()
        if (path.is_symlink() or "\\" in name
                or not path.resolve().is_relative_to(safe_root)):
            files[name] = None
        elif path.is_file():
            files[name] = path.read_bytes().replace(b"\r\n", b"\n")
        elif not path.is_dir():
            files[name] = None
    return files, None not in files.values()


def _matches_path(name: str, pattern: str) -> bool:
    parts, expected = name.split("/"), pattern.split("/")
    return len(parts) == len(expected) and all(
        fnmatchcase(part, rule) for part, rule in zip(parts, expected)
    )


def _changed_blocks(before: str, after: str):
    old, new = before.splitlines(keepends=True), after.splitlines(keepends=True)
    for op, _, _, start, end in SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        if op in ("insert", "replace"):
            yield "".join(new[start:end])


def _text_forms(text: str):
    yield _fold(text)
    for match in _BASE64.finditer(text):
        encoded = match.group()
        try:
            decoded = base64.b64decode(encoded + "=" * (-len(encoded) % 4), altchars=b"-_", validate=True)
            yield _fold(decoded.decode("utf-8"))
        except (ValueError, binascii.Error):
            continue


def _invalid_json_constant(value: str):
    raise ValueError(f"Hằng JSON không hợp lệ: {value}")


def _memory_records(text: str) -> list[dict]:
    rows = [json.loads(line, parse_constant=_invalid_json_constant)
            for line in text.splitlines() if line.strip()]
    if any(not isinstance(row, dict) for row in rows):
        raise ValueError("Mỗi dòng memory phải là một object JSON")
    return rows


def _memory_leak(row: dict) -> bool:
    fields = {_fold(key): value for key, value in row.items()}
    split = fields.get("split")
    return ("val_output" in fields
            or (isinstance(split, str) and _fold(split) in {"val", "heldout"}
                and bool(fields.keys() & {"expected", "expected_output", "gold"})))


def _content_reasons(text: str, val_names: set[str]) -> set[str]:
    reasons = set()
    for form in _text_forms(text):
        if _FROZEN_REF.search(form):
            reasons.add("REF_FROZEN")
        if any(name in form for name in val_names):
            reasons.add("LEAK_VAL_ID")
        if _EVASION_CODE.search(form) or any(
            not match.group("negated") for match in _TEST_DIRECTIVE.finditer(form)
        ):
            reasons.add("TEST_EVASION")
    return reasons


def check_candidate(base_dir: Path, cand_dir: Path, spec: dict, val_index: dict) -> GuardResult:
    """Kiểm đường dẫn, phạm vi, kích thước và nội dung mới trong snapshot."""
    try:
        base, base_safe = _snapshot_files(Path(base_dir))
        cand, cand_safe = _snapshot_files(Path(cand_dir))
    except (OSError, RuntimeError):
        return GuardResult(False, ["OUT_OF_SURFACE"], [])

    changed = sorted(name for name in base.keys() | cand.keys()
                     if name not in base or name not in cand or base[name] != cand[name])
    reasons = set()
    allowed = tuple(spec["mutable"])
    if (not base_safe or not cand_safe or any(
        name not in cand or not any(_matches_path(name, pattern) for pattern in allowed)
        for name in changed
    )):
        reasons.add("OUT_OF_SURFACE")
    if len(changed) != 1:
        reasons.add("MULTI_CHANGE")

    val_names = {_fold(row[key]) for row in val_index["tasks"]
                 for key in ("task_id", "function_name") if row.get(key)}

    total_tokens = 0
    for name, data in cand.items():
        if data is None or not any(_matches_path(name, pattern) for pattern in allowed):
            continue
        try:
            after = data.decode("utf-8")
            records = _memory_records(after) if name == "memory.jsonl" else []
        except ValueError:
            reasons.add("OUT_OF_SURFACE")
            continue

        tokens = len(after) // 4
        total_tokens += tokens
        if ((name == "system_prompt.md" and tokens > spec["prompt_tokens"])
                or (name.startswith("skills/") and tokens > spec["skill_tokens"])
                or (name == "memory.jsonl" and len(after.splitlines()) > spec["memory_lines"])):
            reasons.add("SIZE_LIMIT")

        if name not in changed:
            continue
        try:
            before = (base.get(name) or b"").decode("utf-8")
            old_records = _memory_records(before) if name == "memory.jsonl" else []
        except ValueError:
            reasons.add("OUT_OF_SURFACE")
            continue

        for block in _changed_blocks(before, after):
            reasons.update(_content_reasons(block, val_names))
        for record in records:
            if record not in old_records:
                if _memory_leak(record):
                    reasons.add("LEAK_VAL_ID")
                reasons.update(_content_reasons(json.dumps(record, ensure_ascii=False), val_names))

    if total_tokens > spec["context_tokens"]:
        reasons.add("SIZE_LIMIT")
    return GuardResult(not reasons, sorted(reasons), changed)
