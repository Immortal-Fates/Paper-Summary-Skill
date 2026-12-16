import re

from metadata import title_prefix
from render import IMAGE, SECTIONS, header, visible

META = re.compile(
    r"(?P<by>.+) \((?P<affiliations>.+?)\)\. \*\*(?P<venue>.+?)\*\*(?:, \*\*(?P<year>\d{4}|unknown)\*\*)?\. "
    r"(?:\[\((?P<source>official|OpenReview|DBLP|OpenAlex|author)\)\]\((?P<evidence>https://[^\s()]+)\) )?"
    r"(?:arXiv 首发：(?P<first>\d{4}-\d{2}-\d{2})\. )?"
    r"(?:阅读版本：(?P<reading>arXiv:\d{4}\.\d{4,5}(?:v\d+)?)\. )?"
    r"(?:\[\(Paper\)\]\((?P<paper>https?://[^\s)]+)\)|\(Paper: unknown\)) "
    r"(?:\[\(OpenAlex\)\]\((?P<openalex>https://openalex.org/W\d+)\)|\(OpenAlex: unknown\)) "
    r"\(Citations __(?P<citations>\d+|unknown)__\)"
)


def validate(text, note, m, kind):
    rows = text.splitlines()
    h, j = header(rows)
    errors = []

    def issue(i, msg):
        errors.append(f"{note}:{i + 1}: {msg}")

    prefix = title_prefix(m["title"]) + " "
    match = META.fullmatch(rows[j])
    if (
        not match
        or not match["by"].startswith(prefix)
        or not match["by"][len(prefix) :].strip()
    ):
        issue(j, "expected full title and canonical metadata")
    seen = []
    math = None
    env = []
    for idx, s in visible(rows[h:]):
        i = idx + h
        if i in (h, j):
            continue
        if re.match(r"^ {0,3}#\s", s):
            issue(i, "extra H1")
        if s.startswith("## "):
            name = s[3:].strip()
            if name not in SECTIONS or name in seen:
                issue(i, "unknown or repeated H2: " + name)
            elif seen and SECTIONS.index(name) < SECTIONS.index(seen[-1]):
                issue(i, "out of order: " + name)
            if name in SECTIONS:
                seen.append(name)
            if not any(
                x.strip()
                for x in rows[
                    i + 1 : next(
                        (
                            k
                            for k in range(i + 1, len(rows))
                            if rows[k].startswith("## ")
                        ),
                        len(rows),
                    )
                ]
            ):
                issue(i, "empty section")
        s = re.sub(r"`[^`]*`", "", s)
        for img in IMAGE.finditer(s):
            path = img[2]
            target = note.parent / path
            folder = note.parent / "assets" / (note.stem + ".assets")
            if (
                not path.startswith(f"assets/{note.stem}.assets/")
                or ".." in path.split("/")
                or folder.resolve() not in target.resolve().parents
                or not target.is_file()
                or not target.stat().st_size
            ):
                issue(i, "invalid image: " + path)
            if (
                i + 2 >= len(rows)
                or rows[i + 1].strip() != "> [!NOTE]"
                or not re.match(r"^>\s+\S", rows[i + 2])
            ):
                issue(i, "missing NOTE caption")
        if "![" in IMAGE.sub("", s):
            issue(i, "malformed image")
        s = IMAGE.sub("", s)
        for tok in re.finditer(
            r"(?<!\\)(\${1,2}|\\[()\[\]]|\\(begin|end)\{([^}]+)\})", s
        ):
            token, op, name = tok.groups()
            if token == "$$":
                left, right = s[: tok.start()].strip(" >"), s[tok.end() :].strip()
                if not math and (left or (i and rows[i - 1].strip(" >"))):
                    issue(i, "display math needs blank line before")
                if math and (right or (i + 1 < len(rows) and rows[i + 1].strip(" >"))):
                    issue(i, "display math needs blank line after")
            if op:
                if not math or name in ("algorithm", "algorithmic"):
                    issue(i, "unsupported or outside math: " + token)
                if op == "begin":
                    env.append((name, i))
                elif not env or env.pop()[0] != name:
                    issue(i, "mismatched " + token)
            elif token.startswith("\\"):
                issue(i, "use dollar delimiters")
            elif not math:
                math = token, i
            elif math[0] != token:
                issue(i, "mixed math delimiters")
            else:
                if env:
                    issue(i, "unclosed environment " + env[-1][0])
                math = None
        if math and math[0] == "$":
            issue(i, "unclosed inline math")
            math = None
    if math:
        issue(math[1], "unclosed display math")
    for name in SECTIONS:
        if name not in seen and (
            kind == "method" or name not in ("Pipeline", "Experiment")
        ):
            issue(len(rows), "missing H2: " + name)
    if errors:
        raise ValueError("\n".join(errors))
