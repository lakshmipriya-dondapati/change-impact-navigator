# Change Impact Navigator

## Project overview and six-month build plan

**Status:** Initial project proposal  
**Audience:** Learner building a portfolio for Forward Deployed Engineering roles  
**Working project name:** Change Impact Navigator

> This is a portfolio project proposal, not a claim that the general problem or solution category is new. The first milestone includes checking existing tools and narrowing the workflow so the project has a clear, defensible focus.

## 1. Project at a glance

We will build a tool that helps a small software company understand what might be affected before changing an API field, database column, or business rule. It will trace links across a deliberately small set of technical and operational artifacts, explain why each item may be affected, and produce a human-reviewable validation checklist.

The project is designed as a learning journey as much as a software product. Each phase teaches concepts, applies them to the product, and produces a small public artifact that can be explained in interviews and presentations.

## 2. The problem

In a growing software company, knowledge about how systems depend on each other is spread across API definitions, application code, SQL reports, dashboards, runbooks, and team notes. When a field or behavior changes, an engineer may have to search each place manually to discover downstream effects. Important dependencies can be missed, and reviews take longer because people cannot easily see the evidence behind an impact claim.

### Initial target user

An engineer or technical operations person at a small B2B software company who needs to assess a proposed change across a few services, reports, and documented customer workflows.

### Initial use case

An engineer proposes renaming or changing the meaning of an API field such as `account_status`. The tool finds linked consumers—such as a service, SQL query, dashboard, or runbook—shows the path and source evidence for each possible impact, and suggests checks for a reviewer.

### Why it matters

- Reduces manual searching across scattered artifacts.
- Makes change reviews easier to verify by showing evidence and dependency paths.
- Helps teams make safer changes while keeping a human responsible for decisions.

## 3. What we will build

### Minimum useful version

1. A small fictional-company dataset containing API schemas, service records, SQL queries, dashboard definitions, runbooks, and links between them.
2. A way to describe a proposed change using a source artifact and changed element.
3. A dependency graph that finds reachable downstream artifacts.
4. An impact report listing affected items, the path from the changed item, and the evidence supporting each result.
5. A review checklist that a human can edit or accept.
6. Evaluation examples that measure whether known impacts are found and whether unrelated items are incorrectly included.

### Later version

- A web interface for entering and reviewing changes.
- An API and persistent database.
- Importers for common formats such as OpenAPI and SQL files.
- Optional AI assistance for summarizing evidence or drafting checks, with citations to source artifacts.
- Deployment, logging, monitoring, and a short demonstration environment.

### Explicit boundaries for the first release

- It will use fictional or public sample artifacts, not confidential company data.
- It will provide decision support, not automatically approve or apply changes.
- It will not claim complete coverage of a real production system.
- An AI-generated summary, if added, must be traceable to evidence and labeled as a suggestion.

## 4. How we will make the project specific

The general area of dependency mapping and change analysis already has existing tools. Our portfolio contribution will be a focused demonstration of an end-to-end workflow for a small team: tracing a change across API contracts, SQL analytics, dashboards, and operational documentation, then explaining each finding with a readable evidence path and a reviewer checklist.

During the first two weeks, we will:

1. Review representative existing tools and write down what they cover.
2. Identify one narrow workflow and the user's current manual steps.
3. Create a few realistic change scenarios and expected results.
4. Decide what the prototype will intentionally support and what it will not.

We will describe the result as a focused portfolio implementation, not as a globally unique invention.

## 5. Learning approach

For each concept, use this loop:

1. **Understand:** Explain the concept in plain language and draw or describe a small example.
2. **Practice:** Complete a tiny exercise independent of the full product.
3. **Apply:** Use it in Change Impact Navigator.
4. **Explain:** Write a short note answering what it does, why we chose it, what can go wrong, and how we would explain it to a customer or interviewer.

Topics will include command line, Git, programming fundamentals, data structures, HTTP and APIs, relational data, graph modeling and traversal, testing, frontend basics, cloud deployment, observability, security, evaluation, and customer discovery. The exact programming language and stack will be chosen in the early setup phase based on the learner's machine and goals.

## 6. Six-month roadmap

The roadmap assumes steady progress over six months. Weekly workload can be adjusted; understanding and working increments matter more than rushing through a fixed calendar.

### Month 1 — Foundations and problem discovery

**Learn:** Command line, files and directories, Git/GitHub, programming basics, functions, collections, reading errors, and writing clear project notes.

**Build:** Repository structure, project brief, fictional company scenario, sample artifacts, and manually mapped dependencies.

**Deliver:** A well-documented repository, problem statement, initial competitor/tool scan, and first change scenarios with expected impacts.

### Month 2 — Data modeling and a working core

**Learn:** JSON and structured data, identifiers, relationships, graph concepts, algorithms, complexity at an intuitive level, and input validation.

**Build:** A command-line prototype that loads the sample catalog, represents dependency edges, accepts a proposed change, and returns reachable artifacts.

**Deliver:** A repeatable demo with example inputs and outputs, diagrams, and explanations of the graph model and traversal.

### Month 3 — API and persistence

**Learn:** HTTP, REST, request/response design, status codes, relational databases, schema design, migrations, and error handling.

**Build:** A backend API and database that stores artifacts and dependencies and returns impact reports.

**Deliver:** API documentation, sample requests, database diagram, and a walkthrough of one end-to-end change analysis.

### Month 4 — User experience and evaluation

**Learn:** UI fundamentals, forms and state, accessibility basics, test design, test data, precision and recall, and evaluating system behavior.

**Build:** A simple web interface for selecting a change, inspecting impacted artifacts and evidence paths, and editing a validation checklist. Add a labeled evaluation set.

**Deliver:** A usable local demo, evaluation results, and a short discussion of false positives, missed impacts, and tradeoffs.

### Month 5 — Real-world engineering practices

**Learn:** Deployment concepts, configuration and secrets, logging, monitoring, security basics, CI, and incident-minded design.

**Build:** Deploy the demo, add operational visibility, improve validation and error messages, and document limitations. Add AI summarization only if the evidence-based core works and can be evaluated.

**Deliver:** A deployed portfolio demo if a suitable free or low-cost environment is available, an architecture diagram, and a threat/limitations note.

### Month 6 — FDE readiness and presentation

**Learn:** Discovery interviews, requirements clarification, solution tradeoffs, rollout planning, customer communication, and technical storytelling.

**Build:** Refine one representative user workflow based on feedback; prepare a demo dataset, onboarding guide, and product narrative.

**Deliver:** A polished repository, a 3–5 minute demo, a short presentation, a written case study, and practiced interview answers.

## 7. Implementation plan

### Phase A — Define the workflow

- Write a one-page problem brief and user story.
- Choose the fictional company and one representative change.
- Draw the current manual workflow and the proposed workflow.
- Define what a useful result looks like from the user's perspective.

**Completion check:** A reader can understand the user, trigger, pain, and desired outcome without seeing code.

### Phase B — Create the sample knowledge model

- Define artifact types and stable IDs.
- Define dependency relationships and their provenance.
- Create synthetic OpenAPI, SQL, dashboard, service, and runbook examples.
- Manually label expected impacted and unaffected artifacts for several scenarios.

**Completion check:** The sample scenarios are understandable and expected results can be checked consistently.

### Phase C — Build a transparent analysis engine

- Load and validate the catalog.
- Find downstream dependencies from a selected artifact or element.
- Preserve paths and evidence in results.
- Explain limitations such as incomplete links or ambiguous relationships.

**Completion check:** For the initial scenarios, results match the labeled expected impacts and include an explainable path.

### Phase D — Add service and interface layers

- Expose analysis through a documented API.
- Persist catalog data and analysis runs.
- Build a screen for submitting a change and reviewing its report.
- Make uncertainty and evidence visible to the user.

**Completion check:** A new user can complete the primary workflow using the interface and understand why each result appeared.

### Phase E — Evaluate and deploy

- Maintain a fixed set of scenarios and expected results.
- Track impact coverage and irrelevant-result rate.
- Test invalid inputs and missing relationships.
- Deploy a demo, add logs and basic operational checks, and document setup and teardown.

**Completion check:** Another person can run or access the demo, reproduce an example, and see known limitations.

### Phase F — Present the work

- Write a case study explaining the user problem, discovery, design choices, and results.
- Prepare a short demo with one change scenario.
- Practice explaining graph modeling, evidence, evaluation, and tradeoffs in plain language.
- Include honest metrics from the labeled sample set; do not imply production impact.

**Completion check:** The learner can explain what was built, why it was built this way, what failed, and what they would do next.

## 8. Success measures

We will track measures that can be demonstrated honestly on the sample dataset:

- **Impact coverage:** Share of labeled affected artifacts found by the system.
- **Irrelevant-result rate:** Share of returned artifacts labeled unaffected.
- **Evidence completeness:** Share of findings with a readable source path.
- **Workflow time:** Time for a person to complete a sample review with and without the tool, if tested fairly with participants.
- **Explainability:** Whether a reviewer can state why a particular artifact appeared.

These measurements describe the prototype and its test scenarios. They are not evidence of production reliability unless validated with real users and systems.

## 9. Daily GitHub and learning journal routine

Publish a small, truthful update on days you work. A contribution does not need to be a new feature. It can be a concept note, diagram, scenario, bug fix, evaluation, or a short reflection. Avoid empty or fabricated commits just to maintain a streak.

Suggested daily note:

```text
## What I worked on

## Concept I learned

## What I built or changed

## What surprised me / what failed

## How I checked the result

## Next step
```

For each substantial feature, keep a short decision record: context, options considered, choice, tradeoffs, and follow-up. Never publish credentials, personal data, or confidential customer artifacts.

## 10. Portfolio and interview story

The finished story should follow this sequence:

1. **User and problem:** Who struggles with change reviews and what makes the work difficult?
2. **Discovery:** How did we narrow the workflow, and what assumptions did we test?
3. **Solution:** How does the tool trace dependencies and show evidence?
4. **Engineering choices:** Why this data model, API, interface, and evaluation approach?
5. **Results:** What did the prototype achieve on its labeled scenarios?
6. **Limitations:** What information can it miss, and what requires human review?
7. **Next step:** What would be validated or integrated in a real customer environment?

## 11. Risks and mitigations

| Risk | Mitigation |
| --- | --- |
| Scope grows too large | Keep the first version to one fictional company, a few artifact types, and a handful of scenarios. |
| Project feels generic | Focus on evidence paths across technical and operational artifacts and document the user workflow. |
| Incorrect impact claims | Show provenance, label uncertainty, evaluate against expected results, and require human review. |
| AI distracts from fundamentals | Build and evaluate a transparent baseline before considering AI. |
| Learning becomes passive | Pair each topic with an exercise and an implementation or explanation. |
| Daily posting becomes busywork | Share meaningful learning artifacts at a sustainable pace; do not fake activity. |

## 12. First two weeks

### Week 1

- Set up Git and GitHub basics and create the repository.
- Write the first project brief and explain the idea in your own words.
- Learn command-line navigation, files, commits, and Markdown.
- Create one fictional change scenario and manually list expected affected artifacts.

### Week 2

- Review existing tools in this problem area and summarize their visible capabilities.
- Narrow the user and workflow based on that review.
- Learn programming fundamentals through small exercises with lists, dictionaries, functions, and file input.
- Represent sample artifacts and dependencies in a simple data file.

At the end of week two, revisit the project scope. If the chosen workflow is not compelling, change it before building more layers.

## 13. Project principles

- Learn concepts deeply enough to explain them.
- Build a working increment before adding another technology.
- Keep evidence and uncertainty visible.
- Use fictional data unless explicit permission and safeguards exist for real data.
- Be honest about what was tested and what the results mean.
- Treat user feedback and scope changes as part of the engineering work.
