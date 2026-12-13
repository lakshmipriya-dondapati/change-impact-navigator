"""Load and validate the JSON catalog."""

import json
from pathlib import Path
from typing import Any

from change_impact_navigator.models import Artifact, Catalog, Dependency


class CatalogError(ValueError):
    """Raised when the catalog is unreadable or internally inconsistent."""


def load_catalog(path: Path) -> Catalog:
    """Read a catalog JSON file and check its basic relationship rules."""
    try:
        raw_data = json.loads(path.read_text(encoding="utf-8"))
    except OSError as error:
        raise CatalogError(f"Cannot read catalog '{path}': {error}") from error
    except json.JSONDecodeError as error:
        raise CatalogError(
            f"Catalog '{path}' is not valid JSON at line {error.lineno}, "
            f"column {error.colno}: {error.msg}"
        ) from error

    if not isinstance(raw_data, dict):
        raise CatalogError("The catalog's top level must be a JSON object.")

    raw_artifacts = raw_data.get("artifacts")
    raw_dependencies = raw_data.get("dependencies")
    if not isinstance(raw_artifacts, list):
        raise CatalogError("Catalog must contain an 'artifacts' list.")
    if not isinstance(raw_dependencies, list):
        raise CatalogError("Catalog must contain a 'dependencies' list.")

    artifacts = tuple(
        _read_artifact(item, index) for index, item in enumerate(raw_artifacts)
    )
    dependencies = tuple(
        _read_dependency(item, index)
        for index, item in enumerate(raw_dependencies)
    )

    artifact_ids = [artifact.id for artifact in artifacts]
    if len(artifact_ids) != len(set(artifact_ids)):
        raise CatalogError("Artifact IDs must be unique.")

    known_ids = set(artifact_ids)
    for dependency in dependencies:
        if dependency.source_id not in known_ids:
            raise CatalogError(
                f"Dependency refers to unknown source artifact "
                f"'{dependency.source_id}'."
            )
        if dependency.target_id not in known_ids:
            raise CatalogError(
                f"Dependency refers to unknown target artifact "
                f"'{dependency.target_id}'."
            )

    return Catalog(artifacts=artifacts, dependencies=dependencies)


def _read_artifact(value: Any, index: int) -> Artifact:
    """Convert one JSON object into an Artifact or explain what's missing."""
    if not isinstance(value, dict):
        raise CatalogError(f"Artifact at position {index} must be an object.")
    return Artifact(
        id=_required_text(value, "id", f"artifact at position {index}"),
        name=_required_text(value, "name", f"artifact at position {index}"),
        kind=_required_text(value, "kind", f"artifact at position {index}"),
        description=_required_text(
            value, "description", f"artifact at position {index}"
        ),
    )


def _read_dependency(value: Any, index: int) -> Dependency:
    """Convert one JSON object into a Dependency."""
    if not isinstance(value, dict):
        raise CatalogError(f"Dependency at position {index} must be an object.")
    label = f"dependency at position {index}"
    return Dependency(
        source_id=_required_text(value, "source_id", label),
        target_id=_required_text(value, "target_id", label),
        relationship=_required_text(value, "relationship", label),
        evidence=_required_text(value, "evidence", label),
        source_element=_required_text(value, "source_element", label),
        target_element=_required_text(value, "target_element", label),
    )


def _required_text(value: dict[str, Any], key: str, label: str) -> str:
    """Get a non-empty string field or raise an actionable catalog error."""
    field_value = value.get(key)
    if not isinstance(field_value, str) or not field_value.strip():
        raise CatalogError(f"The {label} must have a non-empty '{key}' field.")
    return field_value.strip()
