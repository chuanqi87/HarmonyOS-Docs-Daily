import hashlib
import threading
from unittest.mock import Mock, patch

from harmonyos_docs.fetching.client import fetch_document
from harmonyos_docs.fetching.markdown import html_to_markdown
from harmonyos_docs.fetching.service import DocumentFetcher
from harmonyos_docs.fetching.storage import (
    document_paths,
    existing_document,
    save_document,
)
from harmonyos_docs.fetching.targets import FetchTarget, select_targets
from harmonyos_docs.files import dump_json, load_json
from harmonyos_docs.http import HttpResult
from tests.helpers import OfflineTestCase


def response(html="<h1>Example</h1>"):
    return {
        "ok": True,
        "http_status": 200,
        "api": "getCenterDocument",
        "title": "Example",
        "html": html,
        "value": {"anchorList": [{"anchorId": "first"}]},
    }


class FetchTests(OfflineTestCase):
    def setUp(self):
        super().setUp()
        self.target = FetchTarget("example", l2_alias="testing")
        self.output = self.root / "corpus"
        self.state = self.root / "state.sqlite3"

    def fetcher(self, fetch, **options):
        return DocumentFetcher(
            out_dir=self.output,
            state_db=self.state,
            fetch=fetch,
            concurrency=1,
            qps=100000,
            sleep=lambda _: None,
            **options,
        )

    def test_local_documents_rebuild_missing_state_without_http(self):
        save_document(self.target, response(), self.output)
        fetch = Mock(side_effect=AssertionError("Should reuse local copy"))
        with self.fetcher(fetch) as worker:
            result = worker.run([self.target, self.target])
        self.assertEqual(result["skipped"], 1)
        self.assertEqual(result["unprocessed"], 0)
        fetch.assert_not_called()

    def test_missing_file_is_fetched_even_with_success_state(self):
        fetch = Mock(return_value=response())
        with self.fetcher(fetch) as worker:
            self.assertEqual(worker.run([self.target])["ok"], 1)
        document_paths(self.target, self.output)["html_path"].unlink()
        with self.fetcher(fetch) as worker:
            self.assertEqual(worker.run([self.target])["unchanged"], 1)
        self.assertEqual(fetch.call_count, 2)

    def test_markdown_source_is_verified_before_reusing_derived_html(self):
        save_document(self.target, response(), self.output)
        paths = document_paths(self.target, self.output)
        paths["md_path"].write_text("# Official Markdown\n", encoding="utf-8")
        meta = load_json(paths["meta_path"])
        meta.update(
            html_derived_from="official_markdown",
            source_content_sha256=hashlib.sha256(
                paths["md_path"].read_bytes()
            ).hexdigest(),
        )
        dump_json(paths["meta_path"], meta)
        fetch = Mock(
            side_effect=AssertionError("Should reuse the verified Markdown source")
        )
        with self.fetcher(fetch) as worker:
            self.assertEqual(worker.run([self.target])["skipped"], 1)
        fetch.assert_not_called()
        paths["md_path"].write_text("# Changed source\n", encoding="utf-8")
        self.assertIsNone(existing_document(self.target, self.output))
        paths["md_path"].write_text("# Official Markdown\n", encoding="utf-8")
        meta.pop("source_content_sha256")
        dump_json(paths["meta_path"], meta)
        self.assertIsNone(existing_document(self.target, self.output))

    def test_force_refresh_compares_hash_and_detects_tampering(self):
        fetch = Mock(return_value=response())
        with self.fetcher(fetch) as worker:
            worker.run([self.target])
        with self.fetcher(fetch, force=True) as worker:
            self.assertEqual(worker.run([self.target])["unchanged"], 1)
        document_paths(self.target, self.output)["html_path"].write_text("corrupt")
        self.assertIsNone(existing_document(self.target, self.output))
        meta_path = document_paths(self.target, self.output)["meta_path"]
        meta = load_json(meta_path)
        meta["content_hash"] = []
        dump_json(meta_path, meta)
        self.assertIsNone(existing_document(self.target, self.output))

    def test_transient_failure_is_retried_but_business_error_is_not(self):
        fetch = Mock(side_effect=[{"ok": False, "http_status": 500}, response()])
        with self.fetcher(fetch) as worker:
            self.assertEqual(worker.run([self.target])["ok"], 1)
        self.assertEqual(fetch.call_count, 2)
        fetch = Mock(
            return_value={
                "ok": False,
                "http_status": 200,
                "error": "document not found",
            }
        )
        with self.fetcher(fetch, force=True) as worker:
            self.assertEqual(worker.run([self.target])["error"], 1)
        self.assertEqual(fetch.call_count, 1)

    def test_circuit_stops_new_tasks(self):
        fetch = Mock(return_value={"ok": False, "http_status": 403, "error": "blocked"})
        targets = [FetchTarget(f"example-{n}", l2_alias="testing") for n in range(8)]
        with self.fetcher(fetch, circuit_threshold=1) as worker:
            result = worker.run(targets)
        self.assertEqual(fetch.call_count, 1)
        self.assertEqual(result["error"], 1)
        self.assertEqual(result["unprocessed"], 7)
        self.assertIn("circuit open", result["stopped_reason"])

    def test_persistence_errors_are_recorded_as_failures(self):
        with (
            self.fetcher(Mock(return_value=response())) as worker,
            patch(
                "harmonyos_docs.fetching.service.save_document",
                side_effect=OSError("full"),
            ),
        ):
            self.assertEqual(worker.run([self.target])["error"], 1)

    def test_circuit_drains_inflight_success_without_dispatching_more_work(self):
        started = threading.Barrier(2, timeout=3)
        release = threading.Event()

        def fetch(target):
            started.wait()
            if target.object_id == "example-0":
                return {"ok": False, "http_status": 403, "error": "blocked"}
            if not release.wait(timeout=3):
                raise AssertionError("Error result was not consumed")
            return response()

        targets = [FetchTarget(f"example-{n}", l2_alias="testing") for n in range(8)]
        with DocumentFetcher(
            out_dir=self.output,
            state_db=self.state,
            concurrency=2,
            qps=100000,
            fetch=fetch,
            circuit_threshold=1,
        ) as worker:
            result = worker.run(targets, progress=lambda *_: release.set())
        self.assertEqual(result["error"], 1)
        self.assertEqual(result["ok"], 1)
        self.assertEqual(result["unprocessed"], 6)

    def test_explicit_alias_overrides_catalog_primary_source(self):
        catalog = self.root / "catalog.json"
        dump_json(
            catalog, {"documents": [{"object_id": "example", "l2_alias": "testing"}]}
        )
        target = select_targets(
            catalog, object_ids=["example.md"], aliases=["getting-started"]
        )[0]
        self.assertEqual(target.l2_alias, "getting-started")

    def test_legacy_override_wins_over_catalog_and_calls_legacy_api(self):
        catalog = self.root / "catalog.json"
        dump_json(
            catalog, {"documents": [{"object_id": "example", "l2_alias": "testing"}]}
        )
        target = select_targets(
            catalog, object_ids=["example"], aliases=[], catalog_name="harmonyos-guides"
        )[0]
        result = HttpResult(
            True, 200, 0, 1, body={"code": 0, "value": {"content": "<p>Body</p>"}}
        )
        with patch(
            "harmonyos_docs.fetching.client.http_post_json", return_value=result
        ) as post:
            self.assertTrue(fetch_document(target)["ok"])
        self.assertEqual(post.call_args.args[0], "getDocumentById")

    def test_success_status_without_body_is_an_error(self):
        result = HttpResult(
            True, 200, 0, 1, body={"code": 0, "value": {"title": "Empty"}}
        )
        with patch(
            "harmonyos_docs.fetching.client.http_post_json", return_value=result
        ):
            self.assertFalse(fetch_document(self.target)["ok"])

    def test_invalid_body_type_is_a_fetch_error(self):
        for value in ({"content": {"content": ["invalid"]}}, ["invalid"]):
            result = HttpResult(True, 200, 0, 1, body={"code": 0, "value": value})
            with (
                self.subTest(value=value),
                patch(
                    "harmonyos_docs.fetching.client.http_post_json", return_value=result
                ),
            ):
                self.assertFalse(fetch_document(self.target)["ok"])

    def test_targets_cannot_escape_the_output_directory(self):
        for oid in ("../secret", "..", "/absolute", "a/b"):
            with self.subTest(oid=oid), self.assertRaises(ValueError):
                FetchTarget(oid, l2_alias="testing")

    def test_markdown_preserves_code_without_inline_ticks_and_skips_scripts(self):
        html = '<style>.hidden {}</style><pre><code class="language-ts">const x = 1;\n\n\ncall();</code></pre>'
        markdown = html_to_markdown(html)
        self.assertEqual(markdown, "```ts\nconst x = 1;\n\n\ncall();\n```")
        self.assertNotIn("hidden", markdown)
