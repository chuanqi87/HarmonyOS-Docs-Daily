from unittest import TestCase

from harmonyos_docs.catalog.renames import replacement


class RenameTests(TestCase):
    def test_requires_confirmed_removal_and_matching_tree_entry(self):
        old = {
            "object_id": "a_b",
            "title": "Title",
            "l2_alias": "guide",
            "in_tree": False,
            "in_llms": True,
        }
        new = dict(old, object_id="a-b", in_tree=True)
        error = "api code=92531031 document not found"
        self.assertEqual(replacement(old, {"a-b": new}, error), "a-b")
        self.assertIsNone(replacement(old, {"a-b": new}, "timeout"))
        for other in [
            None,
            dict(new, title="Other"),
            dict(new, l2_alias="api"),
            dict(new, in_tree=False),
        ]:
            self.assertIsNone(replacement(old, {"a-b": other}, error))
