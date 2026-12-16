import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from discovery import arxiv, claim, openreview, indexes, official
from metadata import line
from note import refresh


class Evidence(unittest.TestCase):
    def test_author(self):
        for text in ("Submitted to C 2026", "Not accepted at C 2026", "Under review at C 2026",
                     "Will be accepted at C 2026", "Accepted at C 2026 but withdrawn",
                     "Accepted to C 2025 or C 2026", "Poster at C 2026"):
            self.assertIsNone(claim(text), text)
        self.assertEqual(claim("Updated version accepted to C 2026 workshops"), ("C 2026 workshops", "2026"))
        self.assertEqual(claim("J. Sci. 12 (2025)", True), ("J. Sci. 12 (2025)", "2025"))
        self.assertIsNone(claim("Submitted to J. Sci. 2025", True))

    def test_arxiv(self):
        html = """<meta name="citation_title" content="Test">
        <meta name="citation_author" content="Lee, A">
        <meta name="citation_arxiv_id" content="2501.12345">
        <meta name="citation_date" content="2025/01/10">
        (this version, v4)<td class="tablecell comments mathjax">Accepted at C 2026 Workshop</td>"""
        facts = {}
        with patch("discovery.fetch", return_value=html):
            for args in [("2501.12346", "Test", ["A Lee"]), ("2501.12345", "Test", ["B Lee"]),
                         ("2501.12345", "Other", ["A Lee"])]:
                with self.assertRaises(ValueError):
                    list(arxiv(*args, facts))
            pub, = arxiv("2501.12345", "Test", ["A Lee"], facts)
        self.assertEqual(facts["first"], "2025-01-10")
        self.assertTrue(pub["url"].endswith("v4"))
        m = dict(title="Test", authors="A Lee", affiliations="U", source="author", venue=pub["venue"],
                 year="2026", evidence=pub["url"], first=facts["first"], reading="arXiv:2501.12345v1",
                 paper="https://arxiv.org/abs/2501.12345v1", openalex="unknown", citations="unknown")
        old = "# Manual\n\n" + line(m) + "\n\nHandwritten"
        self.assertEqual(refresh(old, dict(m, source="unknown", first="unknown", venue=m["reading"],
                                           year="unknown", evidence="unknown"), set()), old)

    def test_decision(self):
        c = {k: {"value": v} for k,v in dict(title="Test", authors=["A"], venue="C 2026 Workshop",
                                             venueid="C/2026/Workshop").items()}
        note = dict(id="a", content=c)
        for status in ["Accept (Poster)", "Reject", "Submitted", "Weak Accept"]:
            reply = dict(id="d", forum="a", replyto="a", invitations=["C/2026/Workshop/-/Decision"],
                         content={"decision": {"value":status}})
            with patch("discovery.fetch", side_effect=[json.dumps(dict(notes=[n])) for n in (note, reply)]):
                self.assertEqual(bool(list(openreview("Test"))), status.startswith("Accept"))

    def test_publication(self):
        row = dict(type="article", title="Test", authorships=[], publication_year=2026, id="https://openalex.org/W1")
        for version in ("acceptedVersion", "publishedVersion"):
            row["primary_location"] = dict(version=version, source=dict(type="journal", display_name="J"))
            with patch("discovery.fetch", return_value=json.dumps(dict(results=[row]))):
                self.assertEqual(bool(list(indexes("Test"))), version == "publishedVersion")
        for session in ("Workshop", "Poster"):
            row = dict(name="Test", decision="Accept", sourceurl="https://openreview.net/group?id=C.cc/2026/Conference",
                       session=session, virtualsite_url="/virtual/2026/poster/1", authors=[])
            with patch("discovery.fetch", return_value=json.dumps(dict(results=[row]))):
                self.assertEqual(bool(list(official("Test", 2026, "C"))), session == "Poster")
