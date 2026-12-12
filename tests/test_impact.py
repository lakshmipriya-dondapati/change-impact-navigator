"""Tests for dependency traversal and its reviewable evidence paths."""

import unittest

from change_impact_navigator.impact import AnalysisError, find_impacts
from change_impact_navigator.models import Artifact, Catalog, Dependency


def make_artifact(artifact_id: str) -> Artifact:
    """Make a small artifact for a focused in-memory graph example."""
    return Artifact(
        id=artifact_id,
        name=artifact_id.title(),
        kind="example",
        description=f"Example artifact {artifact_id}.",
    )


class FindImpactsTests(unittest.TestCase):
    def test_finds_downstream_artifacts_with_paths_and_evidence(self):
        api = make_artifact("api")
        billing = make_artifact("billing")
        report = make_artifact("report")
        dashboard = make_artifact("dashboard")
        unrelated = make_artifact("unrelated")
        catalog = Catalog(
            artifacts=(api, billing, report, dashboard, unrelated),
            dependencies=(
                Dependency("api", "billing", "reads", "Billing reads the API."),
                Dependency("billing", "report", "feeds", "The report uses billing."),
                Dependency("report", "dashboard", "feeds", "The dashboard uses the report."),
            ),
        )

        impacts = find_impacts(catalog, "api")

        self.assertEqual(
            [impact.artifact.id for impact in impacts],
            ["billing", "report", "dashboard"],
        )
        self.assertEqual(
            [artifact.id for artifact in impacts[-1].path],
            ["api", "billing", "report", "dashboard"],
        )
        self.assertEqual(
            impacts[-1].evidence,
            (
                "reads: Billing reads the API.",
                "feeds: The report uses billing.",
                "feeds: The dashboard uses the report.",
            ),
        )
        self.assertNotIn("unrelated", [impact.artifact.id for impact in impacts])

    def test_returns_empty_tuple_when_source_has_no_consumers(self):
        source = make_artifact("source")
        catalog = Catalog(artifacts=(source,), dependencies=())

        self.assertEqual(find_impacts(catalog, "source"), ())

    def test_handles_cycles_without_returning_source_or_duplicates(self):
        source = make_artifact("source")
        first = make_artifact("first")
        second = make_artifact("second")
        catalog = Catalog(
            artifacts=(source, first, second),
            dependencies=(
                Dependency("source", "first", "uses", "Source links to first."),
                Dependency("first", "second", "uses", "First links to second."),
                Dependency("second", "source", "loops to", "Second links back to source."),
            ),
        )

        impacts = find_impacts(catalog, "source")

        self.assertEqual([impact.artifact.id for impact in impacts], ["first", "second"])

    def test_unknown_source_raises_actionable_error(self):
        catalog = Catalog(artifacts=(make_artifact("known"),), dependencies=())

        with self.assertRaisesRegex(AnalysisError, "Unknown source artifact ID 'missing'"):
            find_impacts(catalog, "missing")


if __name__ == "__main__":
    unittest.main()
