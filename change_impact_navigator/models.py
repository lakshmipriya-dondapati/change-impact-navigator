"""Small data classes that describe the catalog and analysis results.

These classes give names and expected types to the data loaded from JSON.
They do not contain the traversal algorithm; that lives in ``impact.py``.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Artifact:
    """One system, report, dashboard, or document in the catalog."""

    id: str
    name: str
    kind: str
    description: str


@dataclass(frozen=True)
class Dependency:
    """A directed link from an upstream source to its downstream consumer."""

    source_id: str
    target_id: str
    relationship: str
    evidence: str


@dataclass(frozen=True)
class Catalog:
    """All artifacts and dependency links known to this prototype."""

    artifacts: tuple[Artifact, ...]
    dependencies: tuple[Dependency, ...]


@dataclass(frozen=True)
class Impact:
    """One possible impact and the evidence path from the changed artifact."""

    artifact: Artifact
    path: tuple[Artifact, ...]
    evidence: tuple[str, ...]
