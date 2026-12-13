"""Tests for field-level traversal and its evidence paths."""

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


def make_dependency(
    source_id: str,
    target_id: str,
    source_element: str,
    target_element: str,
    evidence: str,
) -> Dependency:
    """Create a field mapping from an upstream artifact to its consumer."""
    return Dependency(
        source_id=source_id,
        target_id=target_id,
        relationship="uses",
        evidence=evidence,
        source_element=source_element,
        target_element=target_element,
    )


class FindImpactsTests(unittest.TestCase):
    def test_finds_only_matching_field_links_with_path_and_evidence(self):
        api = make_artifact("api")
        billing = make_artifact("billing")
        report = make_artifact("report")
        dashboard = make_artifact("dashboard")
        runbook = make_artifact("runbook")
        notifications = make_artifact("notifications")
        catalog = Catalog(
            artifacts=(api, billing, report, dashboard, runbook, notifications),
            dependencies=(
                make_dependency("api", "billing", "account_status", "account_status", "Billing reads status."),
                make_dependency("billing", "report", "account_status", "account_status", "Report reads status."),
                make_dependency("report", "dashboard", "account_status", "status_filter", "Dashboard filters on status."),
                make_dependency("api", "runbook", "account_status", "account_status", "Runbook documents status."),
                make_dependency("api", "notifications", "email", "email_address", "Notifications use email only."),
            ),
        )

        impacts = find_impacts(catalog, "api", "account_status")

        self.assertEqual(
            [impact.artifact.id for impact in impacts],
            ["billing", "runbook", "report", "dashboard"],
        )
        dashboard_impact = impacts[-1]
        self.assertEqual(
            [artifact.id for artifact in dashboard_impact.path],
            ["api", "billing", "report", "dashboard"],
        )
        self.assertEqual(
            dashboard_impact.element_path,
            ("account_status", "account_status", "account_status", "status_filter"),
        )
        self.assertEqual(
            dashboard_impact.evidence,
            (
                "uses (account_status → account_status): Billing reads status.",
                "uses (account_status → account_status): Report reads status.",
                "uses (account_status → status_filter): Dashboard filters on status.",
            ),
        )
        self.assertNotIn("notifications", [impact.artifact.id for impact in impacts])

    def test_returns_empty_tuple_when_source_field_has_no_consumers(self):
        source = make_artifact("source")
        target = make_artifact("target")
        catalog = Catalog(
            artifacts=(source, target),
            dependencies=(
                make_dependency("source", "target", "email", "email_address", "Uses email."),
            ),
        )

        self.assertEqual(find_impacts(catalog, "source", "account_status"), ())

    def test_handles_cycles_without_returning_source_or_duplicates(self):
        source = make_artifact("source")
        first = make_artifact("first")
        second = make_artifact("second")
        catalog = Catalog(
            artifacts=(source, first, second),
            dependencies=(
                make_dependency("source", "first", "status", "status", "Source links to first."),
                make_dependency("first", "second", "status", "status", "First links to second."),
                make_dependency("second", "source", "status", "status", "Second loops to source."),
            ),
        )

        impacts = find_impacts(catalog, "source", "status")

        self.assertEqual([impact.artifact.id for impact in impacts], ["first", "second"])

    def test_unknown_source_raises_actionable_error(self):
        catalog = Catalog(artifacts=(make_artifact("known"),), dependencies=())

        with self.assertRaisesRegex(AnalysisError, "Unknown source artifact ID 'missing'"):
            find_impacts(catalog, "missing", "status")


if __name__ == "__main__":
    unittest.main()
