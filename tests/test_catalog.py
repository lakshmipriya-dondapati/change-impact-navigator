"""Tests for JSON catalog loading and validation."""

import json
import tempfile
import unittest
from pathlib import Path

from change_impact_navigator.catalog import CatalogError, load_catalog


class LoadCatalogTests(unittest.TestCase):
    def write_catalog(self, directory: str, content: str) -> Path:
        """Write catalog text to a temporary file for one test."""
        path = Path(directory) / "catalog.json"
        path.write_text(content, encoding="utf-8")
        return path

    def test_loads_valid_catalog(self):
        catalog_data = {
            "artifacts": [
                {
                    "id": "api.accounts",
                    "name": "Accounts API",
                    "kind": "api",
                    "description": "Provides account data.",
                },
                {
                    "id": "service.billing",
                    "name": "Billing service",
                    "kind": "service",
                    "description": "Uses account data.",
                },
            ],
            "dependencies": [
                {
                    "source_id": "api.accounts",
                    "target_id": "service.billing",
                    "source_element": "account_status",
                    "target_element": "account_status",
                    "relationship": "reads",
                    "evidence": "Billing reads the Accounts API.",
                }
            ],
        }

        with tempfile.TemporaryDirectory() as directory:
            path = self.write_catalog(directory, json.dumps(catalog_data))
            catalog = load_catalog(path)

        self.assertEqual(len(catalog.artifacts), 2)
        self.assertEqual(len(catalog.dependencies), 1)
        self.assertEqual(catalog.dependencies[0].source_id, "api.accounts")

    def test_rejects_invalid_json(self):
        with tempfile.TemporaryDirectory() as directory:
            path = self.write_catalog(directory, "{ this is not JSON }")

            with self.assertRaisesRegex(CatalogError, "not valid JSON"):
                load_catalog(path)

    def test_rejects_duplicate_artifact_ids(self):
        artifact = {
            "id": "duplicate",
            "name": "An artifact",
            "kind": "service",
            "description": "Example.",
        }
        catalog_data = {"artifacts": [artifact, artifact], "dependencies": []}

        with tempfile.TemporaryDirectory() as directory:
            path = self.write_catalog(directory, json.dumps(catalog_data))

            with self.assertRaisesRegex(CatalogError, "Artifact IDs must be unique"):
                load_catalog(path)

    def test_rejects_dependency_to_unknown_artifact(self):
        catalog_data = {
            "artifacts": [
                {
                    "id": "known",
                    "name": "Known artifact",
                    "kind": "service",
                    "description": "Example.",
                }
            ],
            "dependencies": [
                {
                    "source_id": "known",
                    "target_id": "missing",
                    "source_element": "status",
                    "target_element": "status",
                    "relationship": "uses",
                    "evidence": "Example relationship.",
                }
            ],
        }

        with tempfile.TemporaryDirectory() as directory:
            path = self.write_catalog(directory, json.dumps(catalog_data))

            with self.assertRaisesRegex(CatalogError, "unknown target artifact 'missing'"):
                load_catalog(path)

    def test_rejects_dependency_missing_source_element(self):
        catalog_data = {
            "artifacts": [
                {
                    "id": "known",
                    "name": "Known artifact",
                    "kind": "service",
                    "description": "Example.",
                }
            ],
            "dependencies": [
                {
                    "source_id": "known",
                    "target_id": "known",
                    "target_element": "status",
                    "relationship": "uses",
                    "evidence": "Example relationship.",
                }
            ],
        }

        with tempfile.TemporaryDirectory() as directory:
            path = self.write_catalog(directory, json.dumps(catalog_data))

            with self.assertRaisesRegex(CatalogError, "non-empty 'source_element'"):
                load_catalog(path)


if __name__ == "__main__":
    unittest.main()
