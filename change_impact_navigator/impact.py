"""Find downstream artifacts with breadth-first graph traversal."""

from collections import deque

from change_impact_navigator.models import Artifact, Catalog, Dependency, Impact


class AnalysisError(ValueError):
    """Raised when the requested change does not identify a known artifact."""


def find_impacts(
    catalog: Catalog, source_id: str, changed_element: str
) -> tuple[Impact, ...]:
    """Return downstream field impacts, ordered by path length.

    A dependency is followed only when its ``source_element`` matches the
    element currently being traced. Its ``target_element`` becomes the element
    to trace in the downstream artifact. Breadth-first search (BFS) explores
    the closest consumers first and preserves artifact, element, and evidence
    paths so each result can be reviewed.
    """
    artifacts_by_id = {artifact.id: artifact for artifact in catalog.artifacts}
    if source_id not in artifacts_by_id:
        raise AnalysisError(f"Unknown source artifact ID '{source_id}'.")

    outgoing: dict[str, list[Dependency]] = {
        artifact_id: [] for artifact_id in artifacts_by_id
    }
    for dependency in catalog.dependencies:
        outgoing[dependency.source_id].append(dependency)

    # Queue entries carry the current element as well as the path so the
    # analysis can distinguish two fields on the same artifact.
    queue = deque([(source_id, changed_element, (source_id,), (changed_element,), ())])
    visited = {(source_id, changed_element)}
    impacts: list[Impact] = []

    while queue:
        current_id, current_element, path_ids, element_path, evidence = queue.popleft()

        for dependency in outgoing[current_id]:
            if dependency.source_element != current_element:
                continue

            next_id = dependency.target_id
            next_element = dependency.target_element
            next_state = (next_id, next_element)
            if next_state in visited:
                continue

            visited.add(next_state)
            next_path = path_ids + (next_id,)
            next_element_path = element_path + (next_element,)
            next_evidence = evidence + (
                f"{dependency.relationship} "
                f"({dependency.source_element} → {dependency.target_element}): "
                f"{dependency.evidence}",
            )
            queue.append(
                (next_id, next_element, next_path, next_element_path, next_evidence)
            )
            impacts.append(
                Impact(
                    artifact=artifacts_by_id[next_id],
                    path=tuple(artifacts_by_id[item_id] for item_id in next_path),
                    element_path=next_element_path,
                    evidence=next_evidence,
                )
            )

    return tuple(impacts)
