from discovery import discover

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen

UNKNOWN = "unknown"


def known(x):
    return x is not None and str(x).strip().lower() not in (
        "",
        UNKNOWN,
        "未核实",
        "none",
        "null",
        "?",
    )


def lookup(doi):
    with urlopen(
        "https://api.openalex.org/works/https://doi.org/" + quote(doi), timeout=8
    ) as r:
        work = json.load(r)
    if str(work.get("doi")).lower() != "https://doi.org/" + doi.lower():
        raise ValueError("DOI mismatch")
    url, n = work.get("id"), work.get("cited_by_count")
    if (
        not re.fullmatch(r"https://openalex.org/W\d+", str(url))
        or type(n) is not int
        or n < 0
    ):
        raise ValueError("invalid OpenAlex response")
    return dict(openalex=url, citations=str(n))


# Inputs are reviewed records, not guesses from search-result snippets.
RANK = {"official": 3, "OpenReview": 3, "DBLP": 2, "OpenAlex": 2, "author": 1}


def publication(records, title, authors):
    def norm(s):
        return " ".join(s.casefold().split())

    if isinstance(authors, str):
        authors = [authors]
    candidates = []
    for item in records:
        source = item.get("source")
        states = {
            "official": ("accepted", "published"),
            "OpenReview": ("accepted",),
            "DBLP": ("published",),
            "OpenAlex": ("published",),
            "author": ("accepted",),
        }
        if item.get("status") not in states.get(source, ()):
            continue
        url = item.get("url", "")
        domain = {"OpenReview": "openreview.net", "OpenAlex": "openalex.org",
                  "DBLP": "dblp.org"}.get(source)
        if not re.fullmatch(r"https://[^\s()]+", url):
            continue
        if domain and not re.match(r"https://(?:www\.)?" + re.escape(domain) + "/", url):
            continue
        venue = item.get("venue", "")
        if not isinstance(venue, str) or not known(venue) or re.search(r"arxiv|corr\b|preprint|submi|under review|withdraw|reject|投稿|在审", venue, re.I):
            continue
        if not re.fullmatch(r"\d{4}", str(item.get("year"))):
            continue
        if not isinstance(item.get("title"), str) or not title or norm(item.get("title", "")) != norm(title):
            continue
        names = item.get("authors")
        if not authors or not isinstance(names, list) or not all(map(known, authors)):
            continue
        if not all(isinstance(a, str) for a in names) or list(map(norm, names)) != list(map(norm, authors)):
            continue
        candidates.append(item)
    return max(candidates, key=lambda x: RANK[x["source"]], default=None)


def prepare(root, verified=None, online=False, confirmed=None):
    if confirmed is None:
        confirmed = set()
    file = root / "metadata.json"
    raw = json.loads(file.read_text(encoding="utf8")) if file.exists() else {}
    authors = raw.get("authors") or [
        f"{c.get('firstName', '')} {c.get('lastName', '')}".strip()
        for c in raw.get("creators", [])
        if c.get("creatorType") == "author"
    ]
    doi = re.sub(r"^https?://doi.org/", "", raw.get("doi") or "", flags=re.I)
    aid = raw.get("arxiv_id") or (raw.get("id") if raw.get("type") == "arxiv" else "")
    url = raw.get("source_url") or raw.get("url")
    venue = None  # Unreviewed publicationTitle may be a submission target.
    reading = base = None
    if aid and re.fullmatch(r"\d{4}\.\d{4,5}(v\d+)?", aid):
        base = aid.split("v")[0]
        versions = set(
            re.findall(
                re.escape(base) + r"v\d+",
                " ".join([aid, url or ""] + [p.stem for p in root.glob("*.pdf")]),
            )
        )
        pdf = root / (base + ".pdf")
        if pdf.is_file() and shutil.which("pdftotext"):
            try:
                page = subprocess.check_output(
                    ["pdftotext", "-f", "1", "-l", "1", str(pdf.resolve()), "-"],
                    timeout=10,
                    stderr=subprocess.DEVNULL,
                ).decode("utf8", "replace")
                versions.update(
                    re.findall(r"(?im)^\s*arxiv:(" + re.escape(base) + r"v\d+)\b", page)
                )
            except (OSError, subprocess.SubprocessError):
                print("PDF version unavailable", file=sys.stderr)
        version = str(raw.get("version") or "")
        if re.fullmatch(r"v?[1-9]\d*", version):
            versions.add(base + "v" + version.lstrip("v"))
        if len(versions) > 1:
            raise ValueError("conflicting arXiv versions")
        aid = next(iter(versions), aid)
        reading = venue = "arXiv:" + aid
        if not url or url == "https://arxiv.org/abs/" + base:
            url = "https://arxiv.org/abs/" + aid
    m = dict(
        title=raw.get("title"),
        authors=authors,
        affiliations=raw.get("affiliations"),
        venue=venue,
        reading=reading,
        source=None,
        evidence=None,
        first=None,
        year=None if base else raw.get("year"),
        paper=url,
        doi=doi,
        openalex=raw.get("openalex_url"),
        citations=raw.get("citations"),
    )
    reviewed = json.loads(Path(verified).read_text(encoding="utf8")) if verified else {}
    records = raw.get("publications", []) + reviewed.pop("publications", [])
    if online and raw.get("title") and isinstance(authors, list) and authors:
        facts, found = discover(base, raw["title"], authors)
        records.extend(found)
        if facts.get("first"):
            m.update(first=facts["first"], year=facts["first"][:4])
            confirmed.update(("first", "year"))
    if reviewed:
        for k, v in reviewed.items():
            if k in {"first", "venue", "source", "evidence", "reading", "year"}:
                continue
            if k not in m:
                raise ValueError("unknown field: " + k)
            if known(v) and v != []:
                confirmed.add(k)
                m[k] = v
    pub = publication(records, raw.get("title") or m["title"], authors or m["authors"])
    if pub and (m["title"] != raw.get("title", m["title"]) or
                (authors and m["authors"] != authors and
                 m["authors"] != (authors[0] + " et al." if isinstance(authors, list) and len(authors) > 3 else
                                  ", ".join(authors) if isinstance(authors, list) else authors))):
        raise ValueError("reviewed identity conflicts with publication")
    if pub:
        m.update(venue=pub["venue"], year=pub["year"], source=pub["source"], evidence=pub["url"])
        confirmed.update(("venue", "year", "source", "evidence"))
    for k, v in m.items():
        if isinstance(v, list):
            v = v[0] + " et al." if k == "authors" and len(v) > 3 else ", ".join(v)
        m[k] = " ".join(str(v).split()) if known(v) else UNKNOWN
    if not known(m["title"]):
        raise ValueError("missing full title")
    if known(m["doi"]):
        arxiv_doi = re.fullmatch(r"10\.48550/arxiv\.(.+)", m["doi"], re.I)
        if arxiv_doi and aid and arxiv_doi[1].split("v")[0] != aid.split("v")[0]:
            raise ValueError("DOI does not match arXiv ID")
        if not known(m["paper"]):
            m["paper"] = "https://doi.org/" + m["doi"]
        if online:
            try:
                m.update(lookup(m["doi"]))
                confirmed.update(("openalex", "citations"))
            except (OSError, ValueError, AttributeError) as e:
                print("OpenAlex unavailable:", e, file=sys.stderr)
    m["publications"] = [pub] if pub else []
    return m


def title_prefix(title):
    return title if title[-1] in ".?!。？！…" else title + "."


def line(m):
    title = title_prefix(m["title"])
    links = " ".join(
        f"[({name})]({m[name.lower()]})"
        if known(m[name.lower()])
        else f"({name}: unknown)"
        for name in ("Paper", "OpenAlex")
    )
    extra = ""
    if known(m.get("source")):
        extra += f" [({m['source']})]({m['evidence']})"
    if known(m.get("first")):
        extra += f" arXiv 首发：{m['first']}."
    if known(m.get("reading")) and m["reading"] != m["venue"]:
        extra += f" 阅读版本：{m['reading']}."
    venue = f"**{m['venue']}**"
    if not re.search(r"\b" + re.escape(m["year"]) + r"\b", m["venue"]) or not known(m["source"]):
        venue += f", **{m['year']}**"
    return (
        f"{title} {m['authors']} ({m['affiliations']}). {venue}.{extra} "
        f"{links} (Citations __{m['citations']}__)"
    )
