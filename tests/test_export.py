from unittest import TestCase

from harmonyos_docs.export import public_text


class ExportTests(TestCase):
    def test_removes_headers_and_signed_query_only(self):
        text = "---\nscraped_at: date\n---\n# A\n[zip](a.zip?HW-CC-KV=V1&HW-CC-Sign=abc)\ncode?HW-CC-KV=***"
        self.assertEqual(
            public_text(text, "source"),
            "[官网原文](source)\n\n# A\n[zip](a.zip)\ncode?HW-CC-KV=***\n",
        )

    def test_refuses_incomplete_or_signed_output(self):
        for text in ("", "HW-CC-Sign=value"):
            with self.assertRaises(ValueError):
                public_text(text, "source")
