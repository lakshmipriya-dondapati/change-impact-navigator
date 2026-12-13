"""Command-line interface for the first project increment."""

import argparse
from pathlib import Path

from change_impact_navigator.catalog import CatalogError, load_catalog
from change_impact_navigator.impact import AnalysisError, find_impacts
from change_impact_navigator.report import render_json, render_text


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CATALOG = PROJECT_ROOT / "data" / "sample_catalog.json"


def build_parser() -> argparse.ArgumentParser:
    """Describe the available command and its inputs."""
    parser = argparse.ArgumentParser(
        prog="change-impact-navigator",
        description="Trace possible downstream impacts of a proposed change.",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    analyze = commands.add_parser(
        "analyze", help="find downstream artifacts from a changed source"
    )
    analyze.add_argument(
        "--catalog",
        type=Path,
        default=DEFAULT_CATALOG,
        help=f"catalog JSON file (default: {DEFAULT_CATALOG})",
    )
    analyze.add_argument(
        "--source",
        required=True,
        help="ID of the changed source artifact, for example api.accounts",
    )
    analyze.add_argument(
        "--element",
        required=True,
        help="field being changed, for example account_status",
    )
    analyze.add_argument(
        "--json",
        action="store_true",
        help="print a machine-readable JSON report",
    )
    return parser


def main() -> int:
    """Run the selected command and return a process exit code."""
    parser = build_parser()
    arguments = parser.parse_args()

    try:
        catalog = load_catalog(arguments.catalog)
        source = next(
            artifact
            for artifact in catalog.artifacts
            if artifact.id == arguments.source
        )
        impacts = find_impacts(catalog, arguments.source, arguments.element)
    except StopIteration:
        parser.error(f"Unknown source artifact ID '{arguments.source}'.")
    except (CatalogError, AnalysisError) as error:
        parser.error(str(error))

    if arguments.json:
        print(render_json(source, arguments.element, impacts))
    else:
        print(render_text(source, arguments.element, impacts))
    return 0
