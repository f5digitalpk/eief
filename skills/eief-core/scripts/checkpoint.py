"""Read a small, project-owned task checkpoint. No network or provider storage."""
from datetime import date, datetime, timezone
import json
import os
import re
import stat

MAX_FILE_BYTES = 12288
OPEN_KINDS = {"hold", "failure", "job", "unknown"}
KINDS = OPEN_KINDS | {"constraint", "decision", "evidence", "resolved"}
TEXT_FIELDS = ("goal", "acceptance", "authority_ref", "next_action")
IDENTIFIER = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}")
REVISION = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})")


def scope(project, task, revision):
    if not all(isinstance(value, str) and IDENTIFIER.fullmatch(value) for value in (project, task)):
        raise ValueError("use a short project and task ID containing letters, digits, dots, underscores or hyphens")
    if not isinstance(revision, str) or not REVISION.fullmatch(revision):
        raise ValueError("supply the full lowercase Git object ID or SHA-256 of the actual candidate")
    return {"project": project, "task": task, "revision": revision}


def draft(path, identity):
    record = {"schema": 1, **identity, **dict.fromkeys(TEXT_FIELDS, ""),
              "reviewed_on": "", "review_by": "", "records": []}
    with open(path, "x", encoding="utf-8", opener=private_open) as output:
        json.dump(record, output, indent=2)
        output.write("\n")


def private_open(path, flags):
    return os.open(path, flags, 0o600)


def unique_keys(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("duplicate JSON field")
        obj[key] = value
    return obj


def short_text(value, limit):
    return (isinstance(value, str) and 0 < len(value) <= limit and value == value.strip()
            and value.isprintable())


def read(path, expected_scope, *, allow_expired=False):
    # Check the opened descriptor before consuming bytes, including on a pipe.
    flags = os.O_RDONLY | getattr(os, "O_NONBLOCK", 0) | getattr(os, "O_BINARY", 0)
    with os.fdopen(os.open(path, flags), "rb") as source:
        if not stat.S_ISREG(os.fstat(source.fileno()).st_mode):
            raise ValueError("checkpoint must be a regular file")
        raw = source.read(MAX_FILE_BYTES + 1)
    if len(raw) > MAX_FILE_BYTES:
        raise ValueError("checkpoint exceeds 12 KiB; compact it against the current sources")
    item = json.loads(raw.decode("utf-8"), object_pairs_hook=unique_keys)
    fields = {"schema", "project", "task", "revision", *TEXT_FIELDS, "reviewed_on", "review_by", "records"}
    if not isinstance(item, dict) or set(item) != fields or type(item["schema"]) is not int or item["schema"] != 1:
        raise ValueError("unknown or incomplete checkpoint schema")
    scope(item["project"], item["task"], item["revision"])
    if any(item[key] != value for key, value in expected_scope.items()):
        raise ValueError("project, task or revision mismatch; rebuild from current records")
    if not all(short_text(item[key], 320) for key in TEXT_FIELDS):
        raise ValueError("complete all summary fields with short single-line text")
    if not all(isinstance(item[key], str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", item[key])
               for key in ("reviewed_on", "review_by")):
        raise ValueError("use YYYY-MM-DD for checkpoint review dates")
    try:
        reviewed = date.fromisoformat(item["reviewed_on"])
        expiry = date.fromisoformat(item["review_by"])
    except (TypeError, ValueError):
        raise ValueError("set reviewed_on and review_by to verified ISO dates") from None
    today = datetime.now(timezone.utc).date()
    if reviewed > today or reviewed > expiry or (today > expiry and not allow_expired):
        raise ValueError("checkpoint review window is stale or in the future; recheck source records")
    records = item["records"]
    if not isinstance(records, list) or len(records) > 32:
        raise ValueError("use at most 32 active records; split the task if needed")
    seen = set()
    for row in records:
        if not isinstance(row, dict) or set(row) != {"id", "kind", "note", "source"}:
            raise ValueError("each checkpoint record needs id, kind, note and source")
        if not short_text(row["id"], 80) or not IDENTIFIER.fullmatch(row["id"]) or row["id"] in seen:
            raise ValueError("invalid or repeated checkpoint record ID")
        if not isinstance(row["kind"], str) or row["kind"] not in KINDS:
            raise ValueError("unknown checkpoint record kind")
        if not short_text(row["note"], 320) or not short_text(row["source"], 200):
            raise ValueError("each record needs a short note and a source reference")
        seen.add(row["id"])
    return item


def compare_open(previous_path, current):
    """An expired predecessor can identify open IDs but cannot authorise reuse."""
    previous = read(previous_path, {"project": current["project"], "task": current["task"]},
                    allow_expired=True)
    if date.fromisoformat(previous["reviewed_on"]) > date.fromisoformat(current["reviewed_on"]):
        raise ValueError("the predecessor was reviewed later than the proposed successor")
    successors = {row["id"]: row for row in current["records"]}
    missing = []
    for row in previous["records"]:
        if row["kind"] in OPEN_KINDS:
            new = successors.get(row["id"])
            if new is None or new["kind"] not in {row["kind"], "resolved"}:
                missing.append(row["id"])
            elif new["kind"] == "resolved" and (new["note"] == row["note"] or new["source"] == row["source"]):
                raise ValueError("supply the resolution outcome and its new evidence reference for " + row["id"])
    if missing:
        raise ValueError("carry forward or explicitly resolve open IDs: " + ", ".join(missing))
