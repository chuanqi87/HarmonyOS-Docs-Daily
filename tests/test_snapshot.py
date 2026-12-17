from datetime import date

from harmonyos_docs.fetching.storage import document_paths, save_document
from harmonyos_docs.fetching.targets import FetchTarget
from harmonyos_docs.files import dump_json, load_json
from harmonyos_docs.snapshot import verify_snapshot
from harmonyos_docs.workspace import Workspace
from tests.helpers import OfflineTestCase
from tests.test_fetching import response


class SnapshotTests(OfflineTestCase):
    def setUp(self):
        super().setUp()
        self.workspace = Workspace(self.root, date(2026, 11, 30))
        self.target = FetchTarget("example", l2_alias="testing")
        dump_json(
            self.workspace.catalog,
            {
                "generated_at": "2026-11-30T10:00:00+08:00",
                "documents": [{"object_id": "example", "l2_alias": "testing"}],
            },
        )
        save_document(self.target, response(), self.workspace.corpus)

    def test_manifest_uses_dated_batch_and_tracks_catalog_changes(self):
        baseline = Workspace(self.root, date(2026, 11, 16))
        dump_json(
            baseline.catalog,
            {"documents": [{"object_id": "old", "l2_alias": "testing"}]},
        )
        verify_snapshot(self.workspace, baseline)
        snapshot = (
            self.root
            / "data/raw/huawei-developer/doccenter-cn/2026-11-30/snapshot.json"
        )
        result = load_json(snapshot)
        self.assertEqual(result["file_count"], 3)
        self.assertEqual(result["previous_snapshot"]["added_object_ids"], ["example"])
        self.assertEqual(result["previous_snapshot"]["removed_object_ids"], ["old"])

    def test_incomplete_corpus_does_not_get_manifest(self):
        document_paths(self.target, self.workspace.corpus)["md_path"].unlink()
        with self.assertRaisesRegex(ValueError, "Missing or invalid"):
            verify_snapshot(self.workspace)
        self.assertFalse((self.workspace.snapshot / "snapshot.json").exists())
