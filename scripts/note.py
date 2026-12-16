#!/usr/bin/env python3
import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from pathlib import Path

from metadata import RANK, known, line, prepare, title_prefix
from render import header, render
from validate import META, validate


def refresh(old, m, confirmed):
    rows = old.splitlines(True)
    _, j = header(rows)
    original = rows[j].rstrip("\r\n")
    candidate = original
    if original.startswith("**" + m["title"] + "**. "):
        candidate = title_prefix(m["title"]) + original[len(m["title"]) + 5:]
        candidate = candidate.replace("[(OA)]", "[(OpenAlex)]")
        candidate = re.sub(r"\(Citations \*\*(\d+)\*\*\)$", r"(Citations __\1__)", candidate)
    match = META.fullmatch(candidate)
    if not match:
        raise ValueError(f"{j + 1}: unsupported metadata; merge manually")
    previous = match.groupdict()
    if not previous["year"]:
        years = re.findall(r"\b(?:19|20)\d{2}\b", previous["venue"])
        if len(years) != 1 or not previous["source"]:
            raise ValueError("missing publication year")
        previous["year"] = years[0]
    by = previous.pop("by")
    prefix = title_prefix(m["title"]) + " "
    if by.startswith(prefix):
        previous["authors"] = by[len(prefix) :].strip()
    elif by != m["authors"]:
        raise ValueError(f"{j + 1}: title or legacy authors mismatch")
    if (
        known(previous["openalex"])
        and known(m["openalex"])
        and previous["openalex"] != m["openalex"]
    ):
        raise ValueError(f"{j + 1}: conflicting OpenAlex work")
    if known(m["source"]) and by.startswith(prefix) and previous["authors"] != m["authors"]:
        raise ValueError("publication author mismatch")
    old_id = re.search(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})", previous.get("paper") or "")
    if old_id and known(m["reading"]) and m["reading"].split(":")[-1].split("v")[0] != old_id[1]:
        raise ValueError("paper ID conflict")
    if previous["venue"].lower() == "arxiv preprint" and known(m["reading"]):
        if not known(m["source"]) and not known(m["first"]):
            return old
        confirmed.add("venue")
    elif previous["venue"].startswith("arXiv:"):
        previous["reading"] = previous["reading"] or previous["venue"]
    elif known(previous["venue"]) and RANK.get(previous["source"], 3) >= RANK.get(m["source"], 0):
        for key in ("venue", "year", "source", "evidence"):
            m[key] = previous[key] or "unknown"
    for k in ("paper", "reading"):
        v = previous[k]
        if k == "reading" and known(v) and known(m[k]) and re.sub(r"v\d+$", "", v) != re.sub(r"v\d+$", "", m[k]):
            raise ValueError("reading ID conflict")
        if (
            known(v)
            and re.search(r"v\d+$", v)
            and re.search(r"v\d+$", m[k])
            and v != m[k]
        ):
            raise ValueError(f"{j + 1}: version conflict: {k}")
    for k, v in previous.items():
        if (
            known(v)
            and k not in confirmed
            and not re.fullmatch(re.escape(v) + r"v\d+", m[k])
        ):
            m[k] = v
    new = line(m)
    if not META.fullmatch(new):
        raise ValueError("invalid new metadata")
    rows[j] = new + rows[j][len(original) :]
    return "".join(rows)


def save(note, before, data):
    if note.is_symlink():
        raise ValueError("refusing symlink")
    with tempfile.NamedTemporaryFile(dir=note.parent, delete=False) as f:
        temp = Path(f.name)
    try:
        temp.write_bytes(data)
        if before is None:
            os.link(temp, note)
        else:
            temp.chmod(note.stat().st_mode & 0o777)
            if note.read_bytes() != before:
                raise ValueError("concurrent edit")
            os.replace(temp, note)
        if note.read_bytes() != data:
            raise ValueError("readback mismatch")
    finally:
        temp.unlink(missing_ok=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument(
        "action", choices=["prepare", "render", "validate", "refresh-metadata"]
    )
    p.add_argument("directory", type=Path, nargs="?", default=Path.cwd())
    p.add_argument("--note", default="NOTES.md")
    p.add_argument("--body", type=Path)
    p.add_argument("--display-title")
    p.add_argument("--verified", help="reviewed JSON fields")
    p.add_argument(
        "--kind", choices=["method", "theory", "survey", "other"], default="method"
    )
    p.add_argument("--replace-sha256", help="authorized full body replacement only")
    net = p.add_mutually_exclusive_group()
    net.add_argument("--openalex", action="store_true")
    net.add_argument("--offline", action="store_true")
    a = p.parse_args()
    if Path(a.note).name != a.note or not a.note.endswith(".md"):
        p.error("--note must be a Markdown basename")
    note = a.directory / a.note
    confirmed = set()
    m = prepare(a.directory, a.verified, not a.offline and a.action != "validate", confirmed)
    if a.action == "prepare":
        print(json.dumps(m, ensure_ascii=False, indent=2))
        return
    before = note.read_bytes() if note.exists() else None
    old = before.decode("utf8") if before is not None else None
    if a.action == "render":
        if not a.body:
            p.error("render requires --body")
        if before is not None:
            if not old or hashlib.sha256(before).hexdigest() != a.replace_sha256:
                raise ValueError("existing note protected; review and authorize first")
        elif a.replace_sha256:
            raise ValueError("replacement target missing")
        if old:
            refresh(old, m, confirmed)
        result = render(
            m, a.body.read_text(encoding="utf8"), note, a.display_title, old
        )
        validate(result, note, m, a.kind)
    elif old is None:
        raise ValueError(f"missing {note}")
    elif a.action == "validate":
        validate(old, note, m, a.kind)
        print("OK", note)
        return
    else:
        result = refresh(old, m, confirmed)
    data = result.encode("utf8")
    if data != before:
        save(note, before, data)
    print(note, hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as e:
        sys.exit(str(e))
