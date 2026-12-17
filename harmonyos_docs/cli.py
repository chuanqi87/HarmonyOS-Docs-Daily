"""Command-line arguments and presentation for documentation workflows."""

import argparse
import math
import sqlite3
import sys
from datetime import date
from pathlib import Path

from . import __version__
from .catalog.service import build_catalog
from .clock import now_shanghai
from .fetching.service import DocumentFetcher
from .fetching.targets import select_targets
from .snapshot import verify_snapshot
from .workspace import Workspace


def _positive_int(value: str) -> int:
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return number


def _positive_float(value: str) -> float:
    number = float(value)
    if not math.isfinite(number) or number <= 0:
        raise argparse.ArgumentTypeError("must be a finite positive number")
    return number


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Maintain the HarmonyOS documentation corpus"
    )
    parser.add_argument("--version", action="version", version=__version__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Knowledge base project root",
    )
    parser.add_argument(
        "--date",
        type=date.fromisoformat,
        default=now_shanghai().date(),
        help="Snapshot date YYYY-MM-DD (default: today in Shanghai)",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    catalog = commands.add_parser("catalog", help="Build a catalog from source indexes")
    catalog.add_argument("--out", type=Path)
    catalog.add_argument("--cache-dir", type=Path)
    catalog.add_argument(
        "--sitemap", type=Path, help="Reuse an existing sitemap XML file"
    )
    catalog.add_argument("--without-sitemap", action="store_true")
    catalog.add_argument(
        "--use-cache",
        action="store_true",
        help="Offline: require all source cache files",
    )
    catalog.set_defaults(handler=_catalog)

    fetch = commands.add_parser(
        "fetch", help="Fetch selected documents or reuse verified local copies"
    )
    fetch.add_argument("--catalog", type=Path)
    fetch.add_argument("--out", type=Path)
    fetch.add_argument("--state-db", type=Path)
    fetch.add_argument("--object-id", action="append", default=[])
    fetch.add_argument("--alias", action="append", default=[])
    fetch.add_argument(
        "--catalog-name",
        default="",
        help="Explicit legacy catalog (requires --object-id)",
    )
    fetch.add_argument("--limit", type=_positive_int)
    fetch.add_argument("--all", action="store_true", help="Select the entire catalog")
    fetch.add_argument("--concurrency", type=_positive_int, default=2)
    fetch.add_argument("--qps", type=_positive_float, default=0.8)
    fetch.add_argument(
        "--force", action="store_true", help="Refresh even complete local documents"
    )
    fetch.set_defaults(handler=_fetch)

    verify = commands.add_parser(
        "verify", help="Verify the corpus and write snapshot.json"
    )
    verify.add_argument(
        "--compare-with", type=date.fromisoformat, help="Previous catalog date"
    )
    verify.set_defaults(handler=_verify)
    return parser


def _catalog(args: argparse.Namespace, workspace: Workspace) -> int:
    if args.sitemap and args.without_sitemap:
        raise ValueError("--sitemap and --without-sitemap cannot be combined")
    output = args.out or workspace.catalog
    report = build_catalog(
        cache_dir=args.cache_dir or workspace.cache,
        out_path=output,
        use_cache=args.use_cache,
        sitemap_path=args.sitemap,
        include_sitemap=not args.without_sitemap,
    )
    print(f"Wrote {len(report['documents'])} catalog entries to {output}")
    return 0


def _fetch(args: argparse.Namespace, workspace: Workspace) -> int:
    if not (args.object_id or args.alias or args.limit or args.all):
        raise ValueError("Choose --object-id, --alias, --limit, or --all")
    targets = select_targets(
        args.catalog or workspace.catalog,
        object_ids=args.object_id,
        aliases=args.alias,
        catalog_name=args.catalog_name,
        limit=args.limit,
    )
    if not targets:
        raise ValueError("No documents matched the selection")
    print(
        f"Selected {len(targets)} documents; concurrency={args.concurrency}, qps={args.qps}"
    )
    with DocumentFetcher(
        out_dir=args.out or workspace.corpus,
        state_db=args.state_db or workspace.state_db,
        concurrency=args.concurrency,
        qps=args.qps,
        force=args.force,
    ) as fetcher:
        result = fetcher.run(
            targets,
            progress=lambda t, status: print(
                f"[{status}] {t.source_key}/{t.object_id}", flush=True
            ),
        )
    print(result)
    return 1 if result["error"] or result["stopped_reason"] else 0


def _verify(args: argparse.Namespace, workspace: Workspace) -> int:
    baseline = (
        Workspace(workspace.root, args.compare_with) if args.compare_with else None
    )
    manifest = verify_snapshot(workspace, baseline)
    print(f"Verified {manifest['documents']} documents in {workspace.snapshot}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = create_parser()
    args = parser.parse_args(argv)
    try:
        return args.handler(args, Workspace(args.root.resolve(), args.date))
    except (OSError, ValueError, RuntimeError, sqlite3.Error) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("Interrupted; completed documents remain reusable.", file=sys.stderr)
        return 130
