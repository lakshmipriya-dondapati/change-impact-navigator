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

Each dependency means the target artifact consumes or uses the named source element. It also records the corresponding element name in the target. The analysis follows the link only when the element being traced matches `source_element`.

| Field | Meaning | Example |
| --- | --- | --- |
| `source_id` | Upstream artifact that may change | `api.accounts` |
| `target_id` | Downstream consumer to inspect | `service.billing` |
| `source_element` | Field on the source artifact used by the link | `account_status` |
| `target_element` | Corresponding field name in the downstream artifact | `account_status` |
| `relationship` | Short label for the link | `reads field` |
| `evidence` | Human-readable reason or source of the relationship | `Billing service mapping...` |

For example, a dependency from `api.accounts` to `service.billing` means that the Billing service reads or relies on information provided by the Accounts API.

## Catalog rules

- Artifact IDs must be unique.
- Every dependency must refer to artifact IDs that exist in `artifacts`.
- Required text fields must be non-empty strings.
- Dependencies are directional. To represent two-way use, add two records with evidence for each direction.
- Field mappings must be maintained in the catalog. The prototype does not inspect source code or schemas to discover them automatically.
- A mapping may rename a field between systems. For example, `account_status` may map to `status_code` in the target.

## Extending the format

For a future schema-aware model, import field definitions from source artifacts and validate that mapped elements exist on both sides. Keep IDs stable and update validation before relying on imported data.
