import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from harmonyos_docs.daily import refresh
from harmonyos_docs.files import dump_json, load_json
from harmonyos_docs.report import compare, fingerprint, render
from harmonyos_docs.workspace import Workspace


class DailyTests(unittest.TestCase):
    def test_noise(self):
        old = "---\ntime: 1\n---\n![x](https://a.dbankcdn.cn/1/x.png?time=1)"
        new = old.replace("1", "2")
        self.assertEqual(fingerprint(old), fingerprint(new))
        self.assertNotEqual(fingerprint(old), fingerprint(new + " added"))

    def test_report(self):
        row = {"title": "title", "hash": "a", "url": "https://developer.huawei.com/"}
        old = {str(i): row for i in range(20)}
        new = {
            **old,
            "20": row,
            "1": dict(row, hash="b"),
            "2": dict(row, title="renamed"),
        }
        del new["0"]
        self.assertEqual(
            list(compare(old, new).values()), [["20"], ["1"], ["2"], ["0"]]
        )
        self.assertIn(
            "正文变化 1",
            render(
                {"date": "before", "documents": old},
                {"date": "after", "documents": new},
            ),
        )
        with self.assertRaises(ValueError):
            compare(old, {})

    def test_failure_and_retry(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            batch = Workspace(root / ".local", date(2026, 12, 17))
            before = {"date": "2026-11-30", "documents": {}}
            after = {"date": "2026-12-17", "documents": {}}
            dump_json(root / "index.json", before)
            dump_json(root / "current/snapshot.json", {"snapshot_date": before["date"]})
            with (
                patch("harmonyos_docs.daily.collect", side_effect=RuntimeError),
                self.assertRaises(RuntimeError),
            ):
                refresh(root, batch)
            self.assertEqual(load_json(root / "index.json"), before)
            dump_json(
                batch.snapshot / "snapshot.json", {"snapshot_date": after["date"]}
            )
            with (
                patch("harmonyos_docs.daily.collect") as collect,
                patch("harmonyos_docs.daily.export_docs"),
                patch(
                    "harmonyos_docs.daily.git",
                    return_value=" M docs/doccenter-test/a.md",
                ),
                patch("harmonyos_docs.daily.make_index", return_value=after),
            ):
                refresh(root, batch)
                refresh(root, batch)
                collect.assert_called_once()
            self.assertEqual(load_json(root / "index.json"), after)
            self.assertTrue((root / "changes/2026-12-17.md").exists())
