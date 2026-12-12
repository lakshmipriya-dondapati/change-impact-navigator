"""Find downstream artifacts with breadth-first graph traversal."""

from collections import deque

from change_impact_navigator.models import Artifact, Catalog, Impact


class AnalysisError(ValueError):
    """Raised when the requested change does not identify a known artifact."""


def find_impacts(catalog: Catalog, source_id: str) -> tuple[Impact, ...]:
    """Return reachable downstream artifacts, ordered by path length.

    Each dependency points from a changed/upstream artifact to a downstream
    consumer. A breadth-first search (BFS) explores the closest consumers
    first. We remember the path and evidence as we visit each artifact so the
    result can explain why it was included.
    """
    artifacts_by_id = {artifact.id: artifact for artifact in catalog.artifacts}
    if source_id not in artifacts_by_id:
        raise AnalysisError(f"Unknown source artifact ID '{source_id}'.")

    outgoing: dict[str, list] = {artifact_id: [] for artifact_id in artifacts_by_id}
    for dependency in catalog.dependencies:
        outgoing[dependency.source_id].append(dependency)

    # Queue entries contain the current artifact ID, the artifact path, and
    # the human-readable evidence collected along that path.
    queue = deque([(source_id, (source_id,), ())])
    visited = {source_id}
    impacts: list[Impact] = []

    while queue:
        current_id, path_ids, evidence = queue.popleft()

        for dependency in outgoing[current_id]:
            next_id = dependency.target_id
            if next_id in visited:
                continue

            visited.add(next_id)
            next_path = path_ids + (next_id,)
            next_evidence = evidence + (
                f"{dependency.relationship}: {dependency.evidence}",
            )
            queue.append((next_id, next_path, next_evidence))
            impacts.append(
                Impact(
                    artifact=artifacts_by_id[next_id],
                    path=tuple(artifacts_by_id[item_id] for item_id in next_path),
                    evidence=next_evidence,
                )
            )

    return tuple(impacts)
