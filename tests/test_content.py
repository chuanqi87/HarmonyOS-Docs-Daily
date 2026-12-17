from unittest.mock import patch

from harmonyos_docs.content import content_hash, strip_cdn_url
from harmonyos_docs.files import atomic_write_text
from harmonyos_docs.http import CircuitBreaker, CircuitOpenError, RateLimiter
from harmonyos_docs.urls import parse_doc_url
from tests.helpers import OfflineTestCase


class ContentTests(OfflineTestCase):
    def test_cdn_signature_changes_do_not_change_fingerprint(self):
        first = '<img src="https://example.com/image?HW-CC-Sign=first&size=2">'
        second = first.replace("first", "second")
        self.assertEqual(content_hash(first), content_hash(second))
        self.assertNotEqual(
            content_hash(first), content_hash(first.replace("size=2", "size=3"))
        )
        self.assertEqual(
            strip_cdn_url("https://example.com/a?HW-CC-Date=1"), "https://example.com/a"
        )

    def test_url_identity_is_shared_by_old_and_new_routes(self):
        self.assertEqual(
            parse_doc_url("/consumer/cn/doc/doccenter-references/api/example.md"),
            ("references", "example", "doccenter"),
        )
        self.assertEqual(
            parse_doc_url(
                "https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/example"
            ),
            ("harmonyos-guides", "example", "legacy"),
        )
        self.assertIsNone(parse_doc_url("https://example.com/doc/example"))

    def test_failed_atomic_replacement_preserves_previous_file(self):
        path = self.root / "result.json"
        path.write_text("previous")
        with (
            patch(
                "harmonyos_docs.files.os.replace", side_effect=OSError("disk failure")
            ),
            self.assertRaises(OSError),
        ):
            atomic_write_text(path, "new")
        self.assertEqual(path.read_text(), "previous")
        self.assertEqual(list(self.root.iterdir()), [path])

    def test_rate_limit_rejects_disabled_or_invalid_values(self):
        for qps in (0, -1, float("nan"), float("inf")):
            with self.subTest(qps=qps), self.assertRaises(ValueError):
                RateLimiter(qps)

    def test_breaker_resets_consecutive_failures_and_stays_open(self):
        breaker = CircuitBreaker(threshold=2)
        for status in (429, 200, 403):
            breaker.record(status)
        breaker.check()
        breaker.record(429)
        with self.assertRaises(CircuitOpenError):
            breaker.check()
