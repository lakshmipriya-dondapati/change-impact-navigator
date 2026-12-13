# Change Impact Navigator

Change Impact Navigator is a small, beginner-friendly command-line prototype for exploring what may be affected by a proposed software change.

Given a source artifact and a changed element, it follows only dependency links that name that element and reports downstream artifacts with the field mapping, path, and evidence behind each result. It uses fictional sample data and does not change any systems.

> This is a learning prototype. Its results are only as complete as the dependency links in its catalog. A person must review every impact report.

## What this first version demonstrates

- Structured data: representing systems and their relationships in JSON.
- A field-level directed graph: representing which fields flow between artifacts.
- Breadth-first search: finding reachable downstream artifacts and a shortest known path.
- Explainability: keeping the relationship evidence alongside every path.
- A command-line interface: accepting user input and printing a readable report.

## Project structure

```text
change-impact-navigator/
├── change_impact_navigator/     # Application code
│   ├── __init__.py
│   ├── __main__.py              # Enables: python -m change_impact_navigator
│   ├── catalog.py               # Reads and validates the JSON catalog
│   ├── cli.py                   # Parses command-line arguments
│   ├── impact.py                # Dependency traversal algorithm
│   ├── models.py                # Names and shapes of our data objects
│   └── report.py                # Turns results into readable output
├── data/
│   └── sample_catalog.json      # Fictional company and dependency links
├── docs/
│   ├── CONCEPTS.md              # Concepts explained with project examples
│   ├── DATA_MODEL.md            # Catalog format and relationship rules
│   ├── IMPLEMENTATION_GUIDE.md  # Step-by-step walkthrough of the code
│   └── PROJECT_PLAN.md          # Six-month project overview and roadmap
└── README.md
```

## Run it

Requirements: Python 3.10 or newer. The prototype uses only the Python standard library.

From the repository root:

```bash
python -m change_impact_navigator analyze \
  --source api.accounts \
  --element account_status
```

To print JSON instead of the human-readable report:

```bash
python -m change_impact_navigator analyze \
  --source api.accounts \
  --element account_status \
  --json
```

The command defaults to `data/sample_catalog.json`. Use `--catalog PATH` to load another catalog.

## Example result

The sample graph contains a path like:

```text
Accounts API.account_status → Billing service.account_status
  → Revenue SQL report.account_status → Revenue dashboard.account_status
```

The report explains each link using the evidence stored in `data/sample_catalog.json`. It is a trace of recorded relationships, not a guarantee that every real dependency is known.

## Learning path through the code

1. Read `data/sample_catalog.json` and `docs/DATA_MODEL.md` to understand the input.
2. Read `change_impact_navigator/models.py` to see how JSON objects become Python objects.
3. Follow `catalog.py` to see how we load the file and catch malformed data.
4. Study `impact.py` to learn graph traversal and why a queue is used.
5. Read `report.py` to see how paths become a human-readable explanation.
6. Follow `cli.py` to see how a user runs the program.

For the reasoning behind each file, start with `docs/IMPLEMENTATION_GUIDE.md` and `docs/CONCEPTS.md`.

## Run the automated tests

The test suite uses Python's built-in `unittest` library; no test package needs to be installed. From the repository root, run:

```bash
python -m unittest discover -s tests -v
```

The tests cover field-specific matching, mapped field names, dependency paths and evidence, an isolated source, cycles, an unknown source, valid catalog loading, malformed JSON, duplicate IDs, and invalid dependency records.

## Current scope and limitations

- The catalog is edited by hand; automatic import is not implemented yet.
- Field mappings are hand-authored examples; the program does not inspect real schemas or code to discover them automatically.
- The traversal can only discover links present in the catalog.
- A returned path means “possibly affected,” not “definitely broken.”
- There is no web interface, database, AI, or production-system integration in this first increment.

## Data safety

Use fictional sample data. Do not commit credentials, personal information, or confidential customer information.

## Next steps

See `docs/PROJECT_PLAN.md` for the roadmap. The next useful increment is to add more fictional scenarios and agree on expected results before adding a database or web interface.
