"""Public evidence adapters. All returned candidates still require publication()."""
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from html import unescape
from urllib.parse import quote
from urllib.request import urlopen


def fetch(url):
    with urlopen(url, timeout=15) as r:
        return r.read(40_000_000).decode("utf8")


def norm(s):
    return " ".join(s.casefold().split())


def claim(text, journal=False):
    text = " ".join(text.split()).strip(" .")
    if not journal:
        m = re.search(r"\b(?:accepted (?:for publication )?(?:at|to|in|by)|published (?:at|in)) (.+)$", text, re.I)
        if not m or re.search(r"\b(?:not|never|if|may|be|wasn't|isn't|previously|earlier|short|extended|rejected|withdrawn|another|other|conditionally|submission)\b", text[:m.start()].split(". ")[-1], re.I):
            return
        text = m[1]
    if re.search(r"submi|under review|preprint|withdraw|reject|pending|arxiv|in review|not accepted|to appear|rescind|retract|\b(?:not|or|and later)\b|[;<>\[\]]", text, re.I):
        return
    years = re.findall(r"\b(?:19|20)\d\d\b", text)
    if re.search(r"[.!?] [A-Z][a-z]+ (?:is|was|has|will)", text):
        return
    if len(years) == 1 and len(text) <= 160 and re.search("[A-Za-z]", text):
        return text, years[0]


def arxiv(base, title, authors, facts):
    url = "https://arxiv.org/abs/" + base
    html = fetch(url)
    tags = {}
    for k, v in re.findall(r'<meta name="citation_(\w+)" content="([^"]*)"', html):
        tags.setdefault(k, []).append(unescape(v))
    names = [" ".join(reversed(a.split(", ", 1))) for a in tags["author"]]
    if (tags["arxiv_id"] != [base] or norm(tags["title"][0]) != norm(title)
            or list(map(norm, names)) != list(map(norm, authors))):
        raise ValueError("identity mismatch")
    facts["first"] = date.fromisoformat(tags["date"][0].replace("/", "-")).isoformat()
    version = re.search(r"this version, (v\d+)\)", html)
    link = url + (version[1] if version else "v1" if "[Submitted on" in html and "last revised" not in html else "")
    for field in ("journal-ref", "comments"):
        cell = re.search(r'<td class="tablecell ' + field + r'[^"]*">(.*?)</td>', html, re.S)
        if cell:
            text = unescape(re.sub("<[^>]*>", "", cell[1]))
            result = claim(text, field == "journal-ref")
            if result:
                yield dict(title=title, authors=names, source="author", status="accepted",
                           venue=result[0], year=result[1], url=link, field=field, statement=text)


def official(title, year, name):
    # Only a main-conference program with explicit acceptance and track ID.
    host = "https://" + name.lower() + ".cc"
    url = f"{host}/static/virtual/data/{name.lower()}-{year}-orals-posters.json"
    try:
        for row in json.loads(fetch(url))["results"]:
            if norm(unescape(row["name"])) != norm(title):
                continue
            path = row["virtualsite_url"]
            if (re.match(r"Accept\b", row["decision"], re.I)
                    and row["sourceurl"].lower().endswith(f"id={name.lower()}.cc/{year}/conference")
                    and re.fullmatch(fr"/virtual/{year}/(?:poster|oral)/\d+", path)
                    and not re.search("workshop", str(row.get("session")), re.I)):
                yield dict(title=unescape(row["name"]), authors=[unescape(a["fullname"]) for a in row["authors"]],
                           venue=name, year=year, source="official", status="accepted", url=host+path, index=url)
    except Exception as e:
        print(url, e, file=sys.stderr)


def openreview(title):
    api = "https://api2.openreview.net/notes"
    for note in json.loads(fetch(api + "/search?term=" + quote(title) + "&content=title"))["notes"]:
        c = note["content"]
        if norm(c["title"]["value"]) != norm(title):
            continue
        forum = note["id"]
        venue = c.get("venue", {}).get("value", "")
        track = c.get("venueid", {}).get("value", "")
        year = re.search(r"\b20\d\d\b", venue)
        if not year or not track or ("workshop" in track.lower() and "workshop" not in venue.lower()):
            continue
        for reply in json.loads(fetch(api + "?forum=" + quote(forum)))["notes"]:
            if (reply.get("forum") == forum and reply.get("replyto") == forum
                    and any(i.startswith(track + "/") and i.endswith("/-/Decision") for i in reply.get("invitations", []))
                    and re.match(r"^Accept(?:ed)?(?:$| \()", reply["content"].get("decision", {}).get("value", ""), re.I)):
                yield dict(title=c["title"]["value"], authors=c["authors"]["value"], venue=venue,
                           year=year[0], source="OpenReview", status="accepted",
                           url="https://openreview.net/forum?id=" + forum + "&noteId=" + reply["id"])


def indexes(title):
    url = "https://api.openalex.org/works?filter=title.search:" + quote(title)
    for row in json.loads(fetch(url))["results"]:
        loc = row.get("primary_location") or {}
        src = loc.get("source") or {}
        if (row.get("type") == "article" and not row.get("is_retracted")
                and loc.get("version") == "publishedVersion" and src.get("type") in ("journal", "conference")):
            yield dict(title=row["title"], authors=[a["author"]["display_name"] for a in row["authorships"]],
                       venue=src["display_name"], year=row["publication_year"], source="OpenAlex",
                       status="published", url=row["id"])


def dblp(title):
    url = "https://dblp.org/search/publ/api?format=json&q=" + quote(title)
    for hit in json.loads(fetch(url))["result"]["hits"].get("hit", []):
        row = hit["info"]
        if row["type"] in ("Journal Articles", "Conference and Workshop Papers") and row["key"].startswith(("conf/", "journals/")):
            names = row["authors"]["author"]
            if not isinstance(names, list):
                names = [names]
            yield dict(title=row["title"].removesuffix(".") if not title.endswith(".") else row["title"],
                       authors=[re.sub(r" \d{4}$", "", a["text"]) for a in names], venue=row["venue"],
                       year=row["year"], source="DBLP", status="published", url=row["url"])


def discover(base, title, authors):
    facts, records = {}, []
    jobs = [(openreview, title), (indexes, title), (dblp, title)]
    jobs.extend((official, title, date.today().year, name) for name in ("NeurIPS", "ICML", "ICLR"))
    if base:
        jobs.append((arxiv, base, title, authors, facts))
    with ThreadPoolExecutor(max_workers=len(jobs)) as pool:
        pending = [(fn.__name__, pool.submit(lambda f, a: list(f(*a)), fn, args)) for fn, *args in jobs]
        for name, future in pending:
            try:
                records.extend(future.result())
            except Exception as e:
                print(name, "unavailable:", e, file=sys.stderr)
    return facts, records
