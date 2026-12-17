from unittest.mock import patch

from harmonyos_docs.catalog.parsers import parse_catalog_tree, parse_llms, parse_sitemap
from harmonyos_docs.catalog.service import build_catalog
from harmonyos_docs.files import dump_json, load_json
from tests.helpers import OfflineTestCase

CHILD_URL = "https://developer.huawei.com/consumer/cn/llms/docs-testing.txt"
DOC_URL = "https://developer.huawei.com/consumer/cn/doc/doccenter-testing/example.md"


def tree_payload():
    return {
        "value": {
            "centerNodeList": [
                {
                    "level": 1,
                    "nodeName": "开发与测试",
                    "children": [
                        {
                            "level": 2,
                            "nodeName": "测试",
                            "nodeAlias": "testing",
                            "catalogTreeList": [
                                {
                                    "nodeName": "Parent",
                                    "relateDocument": "example",
                                    "children": [
                                        {
                                            "nodeName": "Child",
                                            "relateDocument": "child",
                                            "isLeaf": 1,
                                        }
                                    ],
                                }
                            ],
                        }
                    ],
                }
            ]
        }
    }


class CatalogTests(OfflineTestCase):
    def make_cache(self):
        cache = self.root / "cache"
        llms = cache / "llms"
        llms.mkdir(parents=True)
        (llms / "llms.txt").write_text(
            f"update_time: 2026-11-13 12:00:00\n### Development and Testing\n- [Testing]({CHILD_URL})"
        )
        (llms / "docs-testing.txt").write_text(
            f"- [开发与测试-测试-Example]({DOC_URL}): text\n"
        )
        dump_json(cache / "getCenterFullCatalogTree.json", tree_payload())
        return cache

    def test_tree_keeps_documents_on_non_leaf_nodes(self):
        parsed = parse_catalog_tree(tree_payload())
        self.assertEqual(parsed["unique_object_ids"], 2)
        self.assertEqual(parsed["non_leaf_with_object_id"], 1)

    def test_llms_ignores_children_removed_from_the_index(self):
        cache = self.make_cache()
        (cache / "llms" / "docs-stale.txt").write_text(
            f"- [Old]({DOC_URL.replace('example', 'old')})"
        )
        result = parse_llms(cache / "llms")
        self.assertEqual(result["total"], 1)
        self.assertEqual(result["index_update_time"], "2026-11-13 12:00:00")

    def test_cached_build_merges_sources_and_writes_matching_stats(self):
        cache = self.make_cache()
        output = self.root / "catalog_index.json"
        with patch("harmonyos_docs.catalog.service.fetch_llms") as download:
            result = build_catalog(
                cache_dir=cache, out_path=output, use_cache=True, include_sitemap=False
            )
        download.assert_not_called()
        self.assertEqual(len(result["documents"]), 2)
        self.assertEqual(result["comparison"]["intersection"], 1)
        self.assertTrue(
            next(d for d in result["documents"] if d["object_id"] == "example")[
                "in_llms"
            ]
        )
        stats = load_json(self.root / "catalog_stats.json")
        self.assertNotIn("documents", stats)
        self.assertEqual(stats["comparison"], result["comparison"])

    def test_cache_miss_fails_without_downloading_or_overwriting_output(self):
        output = self.root / "catalog_index.json"
        output.write_text("previous")
        with self.assertRaises(FileNotFoundError):
            build_catalog(
                cache_dir=self.root / "missing", out_path=output, use_cache=True
            )
        self.assertEqual(output.read_text(), "previous")
        cache = self.make_cache()
        (cache / "llms" / "docs-testing.txt").unlink()
        with self.assertRaises(FileNotFoundError):
            build_catalog(
                cache_dir=cache, out_path=output, use_cache=True, include_sitemap=False
            )
        self.assertEqual(output.read_text(), "previous")

    def test_sitemap_parser_is_offline_and_preserves_mapping(self):
        path = self.root / "sitemap.xml"
        path.write_text(
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            "<url><loc>https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/example</loc></url>"
            "</urlset>"
        )
        parsed = parse_sitemap(path)
        self.assertEqual(parsed["documents"][0]["catalog"], "harmonyos-guides")
        with self.assertRaises(FileNotFoundError):
            parse_sitemap(self.root / "missing.xml")
