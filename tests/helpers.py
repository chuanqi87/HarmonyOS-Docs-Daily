import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from harmonyos_docs.files import dump_json


class OfflineTestCase(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        network = patch(
            "urllib.request.urlopen",
            side_effect=AssertionError("Unexpected network request"),
        )
        network.start()
        self.addCleanup(network.stop)

    def document(
        self,
        category="doccenter-testing",
        oid="example",
        html="<h1>Example</h1>",
        **meta,
    ):
        path = self.root / "corpus" / category / f"{oid}.html"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html, encoding="utf-8")
        dump_json(
            path.with_suffix(".meta.json"), {"object_id": oid, "title": oid, **meta}
        )
        return path
