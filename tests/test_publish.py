from contextlib import chdir
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from harmonyos_docs.daily import git, publish, refresh
from harmonyos_docs.files import dump_json
from harmonyos_docs.report import make_index
from harmonyos_docs.workspace import Workspace


def snapshot(day: date, body: str) -> Workspace:
    batch = Workspace(Path.cwd() / ".local", day)
    dump_json(
        batch.snapshot / "snapshot.json",
        {"snapshot_date": day.isoformat(), "documents": 1},
    )
    dump_json(
        batch.catalog,
        {"documents": [{"object_id": "page", "l2_alias": "testing", "title": "Page"}]},
    )
    folder = batch.corpus / "doccenter-testing"
    dump_json(folder / "page.meta.json", {})
    (folder / "page.md").write_text(
        f"---\nscraped_at: {day}\n---\n{body}", encoding="utf-8"
    )
    return batch


class PublishTests(TestCase):
    def test_only_docs_changes_reach_remote(self):
        with TemporaryDirectory() as temp, chdir(temp):
            git("init", "-b", "main")
            git("init", "--bare", "-b", "main", "remote.git")
            git("config", "user.name", "Test")
            git("config", "user.email", "test@example.org")
            git("config", "commit.gpgsign", "false")
            git("remote", "add", "origin", str(Path.cwd() / "remote.git"))
            first = snapshot(date(2026, 1, 1), "one")
            dump_json(Path("index.json"), make_index(first.snapshot))
            git("add", "index.json")
            git("commit", "-m", "Baseline")
            for number, body, expected in [
                (2, "one", True),
                (3, "one", False),
                (4, "two", True),
            ]:
                day = date(2026, 1, number)
                batch = snapshot(day, body)
                before = git("rev-parse", "HEAD")
                with self.subTest(day=day), patch("harmonyos_docs.daily.collect"):
                    changed = refresh(Path.cwd(), batch)
                    self.assertEqual(changed, expected)
                    if changed:
                        publish(day.isoformat())
                    self.assertEqual(Path(f"changes/{day}.md").exists(), expected)
                    self.assertEqual(git("rev-parse", "HEAD") != before, expected)
                    self.assertEqual(
                        git("--git-dir=remote.git", "rev-parse", "main"),
                        git("rev-parse", "HEAD"),
                    )
                    self.assertFalse(git("diff", "HEAD", "--", "index.json", "docs"))
