import json
import re
from pathlib import Path
from string import Template

from metadata import line

SECTIONS = "Takeaway|Motivation|Contribution|Prerequisite|Core Mechanism|Pipeline|Experiment|Critical Thinking".split(
    "|"
)
IMAGE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")


def header(lines):
    h = 0
    if lines and lines[0].strip() == "---":
        h = next((i + 1 for i, s in enumerate(lines[1:], 1) if s.strip() == "---"), -1)
    if h < 0:
        raise ValueError("1: unclosed YAML")
    while h < len(lines) and not lines[h].strip():
        h += 1
    if h >= len(lines) or not re.fullmatch(r"# +\S.*", lines[h].rstrip()):
        raise ValueError(f"{h + 1}: expected H1")
    j = h + 1
    while j < len(lines) and not lines[j].strip():
        j += 1
    if j >= len(lines):
        raise ValueError(f"{j + 1}: missing metadata")
    return h, j


def visible(lines):
    fence = None
    for i, s in enumerate(lines):
        if s is None:
            continue
        if fence:
            if re.fullmatch(r" *" + fence[0] + "{" + str(len(fence)) + r",}\s*", s):
                fence = None
        elif match := re.match(r" *(`{3,}|~{3,})", s):
            fence = match[1]
            start = i
        else:
            yield i, s
    if fence:
        raise ValueError(f"{start + 1}: unclosed code fence")


def render(m, body, note, display, old):
    if old:
        lines = old.splitlines(True)
        h, _ = header(lines)
        front = "".join(lines[:h])
        display = lines[h][2:].strip()
    else:
        display = display or m["title"]
        front = (
            "---\naliases:\n"
            + "".join(
                "  - " + json.dumps(a, ensure_ascii=False) + "\n"
                for a in dict.fromkeys([m["title"], display])
            )
            + "---\n"
        )
    rows = body.strip().splitlines()
    if rows and re.fullmatch(r"[-*] +Takeaway", rows[0], re.I):
        rows = [s[2:] if s.startswith("  ") else s for s in rows]
    for i, s in visible(rows):
        key = re.sub(r"^[-*] +|^#{1,6}\s+|^\d+[.)、] *", "", s.strip()).strip("* ")
        key = re.sub(r"^\d+[.)、] *", "", key)
        for name in SECTIONS:
            if key.casefold() == name.casefold():
                rows[i] = "## " + name
        if img := IMAGE.fullmatch(s.strip()):
            path = img[2]
            if "/" not in path:
                path = f"assets/{note.stem}.assets/{path}"
            rows[i] = f"![{img[1]}]({path})"
            j = i + 1
            while j < len(rows) and not rows[j].strip():
                j += 1
            if j < len(rows) and rows[j].startswith("> "):
                if not rows[j].startswith("> [!"):
                    rows[j] = "> [!NOTE]\n" + rows[j]
                for n in range(i + 1, j):
                    rows[n] = None
    t = Path(__file__).resolve().parents[1] / "templates/note.md"
    return Template(t.read_text(encoding="utf8")).substitute(
        front=front,
        display=display,
        bibliography=line(m),
        body="\n".join(s for s in rows if s is not None),
    )
