"""Format analysis results for people and other programs."""

import json
from typing import Any

from change_impact_navigator.models import Artifact, Impact


def render_text(
    source: Artifact,
    changed_element: str,
    impacts: tuple[Impact, ...],
) -> str:
    """Create a readable report with a path and evidence for each result."""
    lines = [
        "CHANGE IMPACT REPORT",
        "=" * 20,
        f"Proposed change: {changed_element} in {source.name} ({source.id})",
        "",
    ]

    if not impacts:
        lines.append("No downstream artifacts were found in the catalog.")
    else:
        lines.append(f"Possible downstream impacts: {len(impacts)}")
        lines.append("")
        for number, impact in enumerate(impacts, start=1):
            path = " -> ".join(
                f"{artifact.name}.{element}"
                for artifact, element in zip(impact.path, impact.element_path)
            )
            lines.append(f"{number}. {impact.artifact.name} [{impact.artifact.kind}]")
            lines.append(f"   Affected element: {impact.element_path[-1]}")
            lines.append(f"   Path: {path}")
            lines.append("   Evidence:")
            for evidence in impact.evidence:
                lines.append(f"     - {evidence}")
            lines.append(f"   Description: {impact.artifact.description}")
            lines.append("")

    lines.extend(
        [
            "Review note: These are possible impacts based on recorded links.",
            "The catalog may be incomplete; a person should verify each result.",
        ]
    )
    return "\n".join(lines)


def render_json(
    source: Artifact,
    changed_element: str,
    impacts: tuple[Impact, ...],
) -> str:
    """Create a stable JSON report for scripts or future applications."""
    result: dict[str, Any] = {
        "change": {"source_id": source.id, "element": changed_element},
        "possible_impacts": [
            {
                "artifact": _artifact_to_dict(impact.artifact),
                "path": [
                    {"artifact": _artifact_to_dict(item), "element": element}
                    for item, element in zip(impact.path, impact.element_path)
                ],
                "evidence": list(impact.evidence),
            }
            for impact in impacts
        ],
        "review_note": (
            "Possible impacts are based on recorded links. "
            "The catalog may be incomplete; verify each result."
        ),
    }
    return json.dumps(result, indent=2)


def _artifact_to_dict(artifact: Artifact) -> dict[str, str]:
    return {
        "id": artifact.id,
        "name": artifact.name,
        "kind": artifact.kind,
        "description": artifact.description,
    }
