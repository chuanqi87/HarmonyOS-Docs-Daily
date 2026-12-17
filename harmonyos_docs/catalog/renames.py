"""Resolve obsolete llms-only IDs after collecting the live tree."""

from ..fetching.state import FetchState
from ..fetching.storage import existing_document
from ..fetching.targets import FetchTarget
from ..files import dump_json, load_json
from ..workspace import Workspace


def replacement(old: dict, rows: dict, error: str) -> str | None:
    if (
        not error.startswith("api code=92531031 ")
        or old["in_tree"]
        or not old["in_llms"]
    ):
        return None
    new_id = old["object_id"].replace("_", "-")
    new = rows.get(new_id)
    if not new or not new["in_tree"] or not old["title"]:
        return None
    if any(old[key] != new[key] for key in ("l2_alias", "title")):
        return None
    return new_id


def resolve_missing(batch: Workspace, failed: list[FetchTarget]) -> None:
    catalog = load_json(batch.catalog)
    rows = {row["object_id"]: row for row in catalog["documents"]}
    state = FetchState(batch.state_db)
    renamed = {}
    try:
        for target in failed:
            reason = state.get(target).get("error") or ""
            oid = target.object_id
            new_id = replacement(rows[oid], rows, reason)
            if not new_id or not existing_document(
                FetchTarget(new_id, target.l2_alias), batch.corpus
            ):
                raise RuntimeError(f"Unresolved document {oid}: {reason[:120]}")
            renamed[oid] = new_id
    finally:
        state.close()
    print("Verified document renames:", renamed, flush=True)
    catalog["renamed_ids"] = renamed
    catalog["documents"] = [row for key, row in rows.items() if key not in renamed]
    dump_json(batch.catalog, catalog)
