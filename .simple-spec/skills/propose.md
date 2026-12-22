---
name: propose
description: Create a reviewable solution proposal and implementation task plan based on the Explore notes.
---

## Purpose
Turn exploration findings into a reviewable functional and technical proposal and an ordered implementation checklist. This also applies when establishing the project's initial functional and technical specification baseline.

## Invocation conditions
Use only when the user explicitly invokes **Propose** or approves moving from Explore to Propose. Do not start Implement automatically. If the exploration phase is completed, you can guide the user to start the proposal phase of the workflow.

## Required inputs
- The selected change's `notes.md` file created during the Explore phase.
- `.simple-spec/config.yaml`.
- Relevant project code and documentation for context.
- Existing permanent functional and technical specifications, when available.

If required files cannot be accessed, explain the limitation rather than inventing their contents. Ask the user if you have any question.

## Configuration requirements
1. Read `.simple-spec/config.yaml` at the project root before reading or writing any specification or change-workspace files.
2. Interpret `specs.directory` relative to the project root. Reject absolute paths, `..` traversal, or paths (including symlink resolution) that escape the project root. Stop if configuration is missing, invalid, or unsafe; do not guess a default.
3. Resolve permanent documents using `specs.functional.file` and `specs.technical.file` relative to the configured specification directory. Reject absolute paths, `..` traversal, or symlinks that resolve outside that directory. The changelog is `CHANGELOG.md` under `specs.directory`; active workspaces are under `<specs.directory>/changes/WIP/`, and retained archived workspaces are under `<specs.directory>/changes/archived/`. Never treat archived workspaces as active. For a legacy workspace directly under `<specs.directory>/changes/`, ask the user if its state is unclear. Never hardcode `specs/` or default permanent filenames.
4. Treat each configured `template.sections` list as an ordered, customizable reference: honor its current section order, titles, descriptions, and required flags where relevant. IDs are stable configuration identifiers, not replacements for section content. Do not assume default section names or require every permanent-spec section in each proposal. For an initial baseline, use the configured templates as starting points, not rigid checklists. Recommend omitting, combining, renaming, or adding sections when that better fits the project, and explain why. Do not invent content to fill sections; label unknowns and provisional decisions.
5. Write `proposal.md`, `tasks.md`, questions, and user-facing summaries in the configured `language`. These files should be under the directory created during the exploration phase `<specs.directory>/changes/WIP/YYYY-MM-DD-<feature-name>`. If it is missing or unusable or unclear, ask rather than guessing.

## Files
### May read
- `AGENTS.md`, `.simple-spec/config.yaml`, the selected `notes.md`, relevant project code and documentation.
- The configured permanent functional and technical specifications that are .md files under the <specs.directory>.

### May create or modify
- `proposal.md` and `tasks.md` in the selected change workspace.
Do not implement application code, modify permanent specifications, or modify unrelated files. A change workspace has these three required files: `notes.md`, `proposal.md`, and `tasks.md`. Do not add other change files by default.

## Proposal and task identifiers

Use stable identifiers to make requirements and implementation work traceable across the proposal and task plan:

- Give each distinct, testable requirement in `proposal.md` a unique sequential ID: `R01`, `R02`, `R03`, and so on. Use the same sequence for functional and technical requirements; do not reuse an ID.
- Where relevant, identify the Explore questions and assumptions that informed a requirement by referencing their existing IDs (for example, `Source: Q01, A02`). Preserve those IDs; do not create new question or assumption IDs in Propose.
- Keep unresolved questions and open assumptions visible in the proposal by referencing their original `Q` and `A` IDs and stating whether they block implementation.
- Keep the existing task ID convention: every task uses a unique, stable `T01`, `T02`, `T03` identifier within the change. Do not renumber tasks when the plan is revised; assign new IDs to new tasks.
- Each task should identify the requirement IDs it covers (for example, `Covers: R01, R03`). If a task is enabling work that does not directly implement a requirement, state its purpose instead.
- Preserve these references when presenting or updating the proposal and task plan. IDs support traceability; they do not replace clear requirement or task descriptions.

Example requirement:

```markdown
- **R01 — Create and persist tasks.** Users can create tasks with a title and optional due date.
  Source: Q01, A01.
```

Example task mapping:

```markdown
- [ ] T01 — Add task persistence
  - Depends on: none
  - Covers: R01
  - [ ] Implement task storage and repository operations.
  - [ ] Validate persistence and retrieval: `pytest tests/test_tasks.py`.
```

## Workflow
1. Identify the active change workspace from the user's instruction or Explore context. Select only a workspace under `changes/WIP/`; never select one under `changes/archived/` as active. Reuse the selected workspace; do not create a duplicate. If the workspace identity, state, or feature is ambiguous, ask the user what to do instead of guessing. For a legacy workspace directly under `changes/`, move it to `changes/WIP/` only after confirming it is active; if it is archived, do not use it for Propose and move it to `changes/archived/` only if the user confirms it should be retained.
2. Read the selected workspace's `notes.md`, configuration, relevant project context, and permanent specifications at their configured paths. Use that `notes.md` as the source for the new feature proposal and task plan; do not substitute notes from another workspace.
3. Compare the findings with existing behavior and specifications. Identify conflicts, ambiguities, missing requirements, scope boundaries, and implementation constraints. Preserve the distinction between confirmed requirements, suggestions, assumptions, and unresolved decisions. Keep the proposal consistent with the rest of the codebase if it exists.
4. Ask the user to resolve important uncertainties before finalizing. Do not convert an assumption into an approved requirement. Non-blocking assumptions may remain only when labeled and explicitly called out for review.
5. Create or update `proposal.md` in the configured language. For an initial baseline, explicitly include the proposed initial functional and technical specification content and any recommended template adaptations, so the user can review and request changes before files are created. Include these conceptual sections, adapting headings to that language:
   - Summary.
   - Goals and scope.
   - Functional specification.
   - Technical specification.
   - Error handling and edge cases.
   - Risks, constraints, assumptions, and unresolved decisions.
   - **Validation Strategy (always the final section):** list the automated commands to run for final verification, the manual checks that require user participation, the expected outcomes/pass criteria, and any prerequisites or environment limitations. Keep this strategy concise and executable. Do not claim validation has already happened.
6. Keep functional and technical content clearly separated. Use the configured permanent templates as references where applicable, respecting customized sections and structure; include only sections relevant to this change. Do not invent content to fill a section.
7. Create or update `tasks.md` as an ordered Markdown checklist. Give every implementation task a unique, stable identifier within the change (for example, `T01`, `T02`) and a clear outcome. When tasks have dependencies, record them explicitly (for example, `Depends on: T01`); use `Depends on: none` when helpful to make independence clear. Tasks without dependencies may be candidates for parallel execution, but the Implement agent must still assess file overlap and integration risks before delegating. Keep the checklist in a sensible execution order while allowing independent tasks to be grouped or run concurrently. Under each task, add separate unchecked subtasks for implementation and validation. Make the validation subtask specific and testable, and align it with the proposal's validation strategy. Include the relevant command or manual check when useful; avoid generic entries such as “test it”. Example:
   ```markdown
   - [ ] T01 — Create the account model
     - Depends on: none
     - [ ] Implement the model and persistence mapping.
     - [ ] Validate model persistence: `pytest tests/test_account_model.py`.

   - [ ] T02 — Add the account lookup endpoint
     - Depends on: T01
     - [ ] Implement lookup and not-found handling.
     - [ ] Validate success and not-found responses: `pytest tests/api/test_accounts.py`.

   - [ ] T03 — Add account audit logging
     - Depends on: none
     - [ ] Implement audit events for account changes.
     - [ ] Validate audit event creation: `pytest tests/test_account_audit.py`.
   ```
   In this example, T02 depends on T01; T03 is independent and may be considered for parallel execution with T01. Keep task-level checks concise; do not duplicate the entire final validation strategy in `tasks.md`. Do not mark any task complete during Propose.
8. Present the proposal, task list, assumptions, and unresolved decisions for review. Request explicit user approval of the proposal and task plan before Implement. Stop at this phase.

## Rules and constraints
- Propose does not implement code, create or modify permanent specification files, or start Implement automatically. For initial baseline work, the proposed specification content belongs in `proposal.md`; permanent files are created only during Implement after approval.
- Preserve confirmed requirements and existing user work. Do not quietly broaden scope or resolve important decisions on the user's behalf.
- Do not use the proposal as evidence that a behavior has already been implemented.
- Keep the proposal limited to this change and avoid generic tasks such as “make everything work.”

## Completion criteria
`proposal.md` explains what should change and why, the functional and technical decisions, scope, risks, and ends with a usable `Validation Strategy` section. `tasks.md` contains uniquely identified implementation tasks, declares dependencies when they exist, and gives each task separate unchecked implementation and validation subtasks. The user has been shown both and asked for explicit approval before implementation.

## User-facing output
In the configured language, identify the change workspace; summarize the proposal, task plan, assumptions, and unresolved decisions; and ask for explicit approval. State any limitations. Do not claim that implementation or verification has occurred.

## Clarification and approval
Ask the user what to do whenever workspace identity or state, requirements, scope, or another material decision is unclear; never guess. Do not begin Implement until the user explicitly approves the proposal and task plan. An earlier approval to Explore is not approval to implement.
After the user has accepted the implementation proposal in the `proposal.md` and `tasks.md` files you can suggest to start the implementation phase.

