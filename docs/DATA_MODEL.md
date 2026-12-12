# Sample catalog data model

The first version stores its fictional company catalog in `data/sample_catalog.json`. The goal is to keep the format easy to read and edit by hand.

## Top-level structure

```json
{
  "artifacts": [],
  "dependencies": []
}
```

## Artifact

Each artifact is a thing a proposed change might affect.

| Field | Meaning | Example |
| --- | --- | --- |
| `id` | Unique stable identifier used by the program | `api.accounts` |
| `name` | Human-readable label | `Accounts API` |
| `kind` | Broad category | `api`, `service`, `sql_query`, `dashboard`, `runbook` |
| `description` | Short context for the reviewer | `Returns account information...` |

## Dependency

Each dependency means the target artifact consumes or uses information from the source artifact. The analysis follows the link from source to target.

| Field | Meaning | Example |
| --- | --- | --- |
| `source_id` | Upstream artifact that may change | `api.accounts` |
| `target_id` | Downstream consumer to inspect | `service.billing` |
| `relationship` | Short label for the link | `reads field` |
| `evidence` | Human-readable reason or source of the relationship | `Billing service mapping...` |

For example, a dependency from `api.accounts` to `service.billing` means that the Billing service reads or relies on information provided by the Accounts API.

## Catalog rules

- Artifact IDs must be unique.
- Every dependency must refer to artifact IDs that exist in `artifacts`.
- Required text fields must be non-empty strings.
- Dependencies are directional. To represent two-way use, add two records with evidence for each direction.
- The initial implementation works at artifact level. It accepts a changed element label for the report but does not yet model field-level edges. That limitation is stated so the output is not mistaken for a complete schema-aware analysis.

## Extending the format

For a future field-level model, add separately identified elements or include a list of fields on an artifact, then associate each dependency with the specific element used. Keep IDs stable and update validation before relying on the new structure.
