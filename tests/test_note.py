import base64
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
from metadata import prepare  # noqa: E402
from render import SECTIONS  # noqa: E402


class Note(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.d = Path(t.name)
        self.body = self.d / "body.md"
        self.note = self.d / "NOTES.md"
        (self.d / "metadata.json").write_text(
            json.dumps(
                dict(
                    title="PSD: Test?",
                    authors=list("ABCD"),
                    arxiv_id="2605.15609v1",
                    doi="10.48550/arXiv.2605.15609",
                    year=2026,
                )
            )
        )
        self.body.write_text("\n".join(f"### {s}\n内容 $x$\n" for s in SECTIONS))
        self.args = ("render", "--body", self.body)

    def cli(self, action, *args, fail=False):
        r = subprocess.run(
            [sys.executable, "-B", SCRIPTS / "note.py", action, self.d, "--offline", *args],
            capture_output=True,
            text=True,
        )
        self.assertEqual(r.returncode, int(fail), r.stderr)
        return r.stderr if fail else r.stdout

    def test_title_refresh(self):
        self.cli(*self.args, "--display-title", "PSD")
        old = self.note.read_text()
        self.assertIn("# PSD\n\nPSD: Test? A et al.", old)
        self.assertIn('  - "PSD"', old)
        self.assertIn("protected", self.cli(*self.args, fail=True))
        self.assertEqual(old, self.note.read_text())
        reviewed = self.d / "input.json"
        reviewed.write_text('{"affiliations":"Lab","citations":0}')
        self.note.write_bytes(
            old.replace("# PSD", "# 手改").replace("\n", "\r\n").encode()
        )
        previous = self.note.read_bytes()
        self.cli("refresh-metadata", "--verified", reviewed)
        saved = self.note.read_bytes()
        self.assertIn(b"(Lab)", saved)
        self.assertEqual(saved.splitlines(True)[8:], previous.splitlines(True)[8:])
        self.cli("refresh-metadata", "--offline")
        self.assertEqual(saved, self.note.read_bytes())
        self.cli(*self.args, "--replace-sha256", hashlib.sha256(saved).hexdigest())
        self.assertIn("# 手改", self.note.read_text())
        self.assertIn("__0__", self.note.read_text())
        self.cli("validate")

    def test_failures(self):
        good = self.body.read_text()
        for bad in [
            "## Takeaway",
            "# second",
            r"$$\begin{array}x\end{aligned}$$",
            "$unfinished",
            r"\(x\)",
            "![missing](missing.png)",
        ]:
            self.body.write_text(good + "\n" + bad)
            self.assertIn("NOTES.md:", self.cli(*self.args, fail=True))
            self.assertFalse(self.note.exists())

    def test_survey(self):
        folder = self.d / "assets/NOTES.assets"
        folder.mkdir(parents=True)
        (folder / "fig.png").write_bytes(
            base64.b64decode(
                "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII="
            )
        )
        self.body.write_text(
            "\n".join(
                f"## {s}\n内容\n"
                for s in SECTIONS
                if s not in ("Pipeline", "Experiment")
            )
            + "\n![表](fig.png)\n> Table 1"
        )
        self.assertIn("missing H2", self.cli(*self.args, fail=True))
        self.cli(*self.args, "--kind", "survey")
        self.assertIn("assets/NOTES.assets/fig.png)\n> [!NOTE]", self.note.read_text())
        self.cli("validate", "--kind", "survey")

    def test_legacy(self):
        self.cli(*self.args)
        old = self.note.read_text().replace("PSD: Test? A et al.", "A et al.")
        self.note.write_text(old)
        self.cli("validate", fail=True)
        self.cli("refresh-metadata")
        self.assertEqual(
            self.note.read_text(), old.replace("A et al.", "PSD: Test? A et al.")
        )
        self.cli("validate")
        self.assertIn(
            "protected", self.cli(*self.args, "--replace-sha256", "stale", fail=True)
        )

    def test_publications(self):
        self.cli(*self.args, "--display-title", "我的标题")
        reviewed = self.d / "review.json"
        official = dict(title="PSD: Test?", authors=list("ABCD"), venue="Conf",
                        source="official", year=2027, status="accepted",
                        url="https://conf.example/poster/1")
        author = dict(official, source="author", venue="Author")
        dblp = dict(official, source="DBLP", status="published",
                    venue="Proceedings", url="https://dblp.org/rec/a")
        forum = dict(official, source="OpenReview", url="https://openreview.net/forum?id=x")

        def check(records, venue):
            reviewed.write_text(json.dumps(dict(publications=records)))
            self.assertEqual(prepare(self.d, reviewed)["venue"], venue)

        check([dict(official, title="Other"), dict(official, authors=["A"]),
               dict(forum, status="submitted"), dict(dblp, venue="CoRR"),
               dict(official, status="under review")], "arXiv:2605.15609v1")
        check([author], "Author")
        check([author, dblp], "Proceedings")
        check([dblp, forum], "Conf")
        check([author, dblp, official], "Conf")
        self.cli("refresh-metadata", "--verified", reviewed)
        saved = self.note.read_text()
        self.assertIn("# 我的标题", saved)
        self.assertIn("**Conf**, **2027**. [(official)]", saved)
        self.assertIn("阅读版本：arXiv:2605.15609v1.", saved)
        self.cli("validate")
        check([author], "Author")
        self.cli("refresh-metadata", "--verified", reviewed)
        self.cli("refresh-metadata", "--offline")
        self.assertEqual(saved, self.note.read_text())

    def test_offline(self):
        with patch(
            "metadata.lookup", side_effect=OSError("simulated outage")
        ) as lookup:
            self.assertEqual(prepare(self.d)["citations"], "unknown")
            lookup.assert_not_called()
            with patch("metadata.discover", return_value=({}, [])):
                self.assertEqual(prepare(self.d, online=True)["openalex"], "unknown")


if __name__ == "__main__":
    unittest.main()
