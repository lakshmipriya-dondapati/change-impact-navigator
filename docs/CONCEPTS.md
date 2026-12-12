# Concepts used in Change Impact Navigator

This document explains the ideas behind the first implementation in plain language. Each section connects a general software concept to files in this repository.

## 1. Data modeling

Data modeling means deciding what information the program needs and how to represent it. Our catalog contains two kinds of records:

- **Artifacts:** APIs, services, queries, dashboards, or runbooks.
- **Dependencies:** evidence-backed links between two artifacts.

The JSON file in `data/sample_catalog.json` is the stored representation. `models.py` defines Python data classes for the same concepts.

## 2. Identifiers

Names can change or repeat, so the program uses stable IDs such as `api.accounts` to refer to an artifact. A dependency points to IDs rather than copying artifact names. The catalog loader checks that every referenced ID exists.

## 3. Directed graphs

A graph is a set of nodes and connections. Here, artifacts are nodes and dependency records are directed connections. An arrow from the Accounts API to the Billing service means the Billing service consumes information from the API and may need review if the API changes.

```text
Accounts API → Billing service → Monthly revenue SQL report → Revenue dashboard
      └──────→ Account review runbook
```

Direction matters: we follow arrows from the changed source toward downstream consumers.

## 4. Breadth-first search (BFS)

Breadth-first search explores a graph in expanding layers. It first checks direct consumers, then their consumers, and so on. The implementation in `impact.py` uses a queue:

1. Put the changed source in the queue.
2. Remove the next artifact from the front.
3. Add each not-yet-seen consumer to the back.
4. Keep the path and evidence used to reach that consumer.
5. Continue until no more artifacts remain.

The `visited` set prevents cycles from causing an endless loop or duplicate results. With a queue, BFS finds the shortest path in number of links for each artifact.

## 5. Provenance and explainability

Provenance is information about where a result came from. Each dependency has evidence text, and each impact result retains the evidence along its path. This helps a reviewer inspect the reason for a result instead of seeing an unexplained warning.

The evidence in our sample catalog is fictional and illustrative. In a real integration, evidence should point to an actual file, query, configuration, or other source and include enough context for a human to verify it.

## 6. Validation and errors

Input validation checks that data has the expected shape before the analysis begins. `catalog.py` checks required text fields, unique artifact IDs, and references to known artifacts. If an input is invalid, the program shows an actionable error rather than failing later with an obscure exception.

## 7. Command-line interface

A command-line interface (CLI) lets a person give the program inputs through a terminal. `cli.py` defines the command and options using Python's built-in `argparse` module. This gives us a simple interface before we learn web forms and APIs.

## 8. Limits of the result

The program follows recorded links; it does not inspect a real codebase or prove that a change will break something. Missing links cause missed impacts. Broad links may produce false alarms. That is why the report says **possible impacts** and keeps a human reviewer responsible for decisions.
