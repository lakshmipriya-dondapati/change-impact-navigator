# Step-by-step implementation guide

This guide follows the flow of one analysis from the input file to the printed report.

## Step 1: Describe the sample world

Open `data/sample_catalog.json`. It defines six fictional artifacts and four directional links. The Accounts API connects to the Billing service and the Account review runbook. Billing connects to a SQL report, which connects to a dashboard. The Notification service is intentionally disconnected so learners can see that unrelated items do not appear in the result.

## Step 2: Name the data shapes

`change_impact_navigator/models.py` defines four frozen data classes:

- `Artifact` describes one catalog item.
- `Dependency` describes one directed, evidence-backed link.
- `Catalog` groups the artifact and dependency collections.
- `Impact` holds a possible affected artifact, its full path, and its evidence.

The data classes keep the rest of the program from passing around loosely structured dictionaries everywhere.

## Step 3: Load and validate input

`catalog.py` reads JSON and converts each record to a data class. It checks for required fields, duplicate IDs, and dependencies pointing to missing artifacts. `CatalogError` gives the CLI a clear message to show when input is invalid.

This boundary is useful: parsing and data checks happen once, before analysis logic runs.

## Step 4: Build a lookup and adjacency list

`impact.py` builds two structures:

- `artifacts_by_id`: a dictionary for finding an artifact quickly by ID.
- `outgoing`: a dictionary mapping each artifact ID to the dependencies that start there.

This adjacency-list representation is a common way to store graphs. It is compact when each artifact has only a few outgoing links.

## Step 5: Traverse with a queue

`find_impacts` starts by putting the source artifact in a queue. It repeatedly removes an item, adds each unseen downstream target, and records the path and evidence. The visited set prevents repeated work and protects against cycles.

The function returns one `Impact` per reachable downstream artifact, in breadth-first order. It does not include the source itself.

## Step 6: Format the result

`report.py` keeps presentation separate from analysis. It can render the same results as readable text or JSON. Text is convenient for a person; JSON is useful for a future API or web interface.

## Step 7: Provide a command

`cli.py` defines the `analyze` command and its arguments. `__main__.py` lets Python start the CLI with `python -m change_impact_navigator`. The default catalog path is based on the project directory, so the command works when run from the repository root.

## Step 8: Trace an example end to end

For `--source api.accounts --element account_status`:

1. The CLI loads the catalog.
2. The loader checks the catalog and creates Python objects.
3. The CLI finds the named source artifact.
4. The graph traversal finds the Billing service and Account review runbook.
5. It continues from Billing to the SQL report and then the dashboard.
6. The formatter prints each artifact, path, evidence, and review note.

The element name appears in the report so the proposed change is clear. The initial graph is artifact-level, so it currently follows all outgoing links from the source artifact, not only links to that exact field. Field-level precision is a future improvement.

## Suggested reading order

1. `README.md` for the purpose and run command.
2. `docs/DATA_MODEL.md` and the JSON sample for input structure.
3. `docs/CONCEPTS.md` for graph and BFS explanations.
4. `models.py`, `catalog.py`, `impact.py`, `report.py`, and `cli.py` in that order.

## Next implementation increments

1. Add a few more sample change scenarios and manually label expected impacted artifacts.
2. Add field-level relationships so the graph can distinguish which API field a consumer uses.
3. Add a formal test suite and run it as part of the learning plan.
4. Add a small HTTP API after the core behavior is understood.
5. Add persistence and a web interface only after the command-line workflow is clear.
