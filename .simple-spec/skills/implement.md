---
name: implement
description: Implement an approved change that has completed the Explore and Propose phases.
---

## Purpose
Implement an approved change incrementally, verify each task's completion criteria, and keep the task checklist accurate.

## Invocation conditions
Use only when the user explicitly invokes **Implement** and the current proposal and task plan have explicit user approval. Do not advance to Archive automatically. Check the tasks that need to be implemented in `tasks.md`. If none left, please inform the user. 

## Required inputs
- The selected change's approved `proposal.md` and `tasks.md` under `<specs.directory>/changes/WIP/YYYY-MM-DD-<feature-name>`.
- `.simple-spec/config.yaml`.
- Relevant project code, documentation, and permanent specifications.
- Evidence of the user's approval of the current proposal and task plan.

If required inputs or approval cannot be confirmed, explain what is missing and pause before implementation.

## Configuration requirements
1. Read `.simple-spec/config.yaml` at the project root before reading or writing any specification, changelog, or change-workspace file.
2. Interpret `specs.directory` relative to the project root. Reject absolute paths, `..` traversal, or paths (including symlink resolution) that escape the project root. Stop if configuration is missing, invalid, or unsafe; do not guess a default.
3. Resolve permanent documents from `specs.functional.file` and `specs.technical.file`, relative to the configured specification directory. Reject absolute paths, `..` traversal, or symlinks that resolve outside that directory. Resolve active workspaces under `changes/WIP/` and retained archived workspaces under `changes/archived/`. Never treat an archived workspace as active. For a legacy workspace directly under `changes/`, ask the user if its state is unclear; move a confirmed active workspace to WIP, or a confirmed archived workspace to `archived/` only if it should be retained, preserving its folder name. Never hardcode `specs/` or default permanent filenames.
4. Use the configured `language` for generated change artifacts and user-facing summaries. If it is missing or unusable, ask rather than guessing.
5. Interpret YAML as workflow input; do not add executable configuration parsing.

## Files
### May read
- `AGENTS.md`, `.simple-spec/config.yaml`, the selected `proposal.md` and `tasks.md`.
- Relevant project code and documentation, plus configured permanent specifications.

### May create or modify
- Application files needed for approved tasks.
- The configured permanent functional and technical specification files only when the approved proposal explicitly establishes the initial baseline and the corresponding files are missing or not meaningfully populated. Create them from the approved proposal, following approved template adaptations; preserve meaningful existing content.
- The selected `tasks.md`, to record progress and verified completion.
- `proposal.md` only when a material change is explicitly approved by the user; record the agreed change while preserving prior decisions and traceability.

Preserve all existing user changes. Implement only the selected approved proposals under `changes/WIP/`; do not modify archived or unrelated change workspaces. Permanent specifications may be created only for an explicitly approved initial-baseline proposal; ordinary changes must not modify them in Implement.

## Workflow
1. Resolve the selected active change under `changes/WIP/` and confirm the current proposal and task plan have explicit user approval. Never implement a workspace under `changes/archived/`. For a legacy workspace directly under `changes/`, move it to WIP only after confirming it is active. If it is confirmed archived and the user wants it retained, move it to `changes/archived/` without implementing it. A clear user request to begin Implement can serve as approval only when it refers to the proposal and plan already presented; if workspace state or approval is uncertain, ask the user what to do.
2. Read the proposal, checklist, relevant code and docs, and permanent specifications at configured paths when present. Identify task dependencies and completion criteria. For an approved initial-baseline task, create the configured specification files from the reviewed content in `proposal.md`, applying agreed template adaptations. Do not silently replace meaningful existing specifications; pause if the proposal and current files conflict.
3. Implement the smallest coherent unit within the approved scope. Preserve unrelated work and avoid unrelated refactoring.
4. Validate each task incrementally as its implementation is completed. Run the task's planned checks from `tasks.md` and the proposal, plus any additional relevant checks needed to establish its completion criteria. Compare actual results with the criteria. Do not claim a command ran if it did not, hide failures, or remove tests to make the change pass.
5. Update the two subtasks independently in `tasks.md`: check the implementation subtask only when the work is complete, and check the validation subtask only after its checks pass. Record concise, reproducible evidence directly under the validation subtask, such as the exact command and result. Example:
   ```markdown
   - [x] T01 — Add the account lookup endpoint
     - [x] Implement lookup and not-found handling.
     - [x] Validate success and not-found responses: `pytest tests/api/test_accounts.py`.
       Evidence: `pytest tests/api/test_accounts.py` — 8 passed.
   ```
   For manual checks, record what was checked, who performed it when known, and the observed outcome. A checked box alone is not evidence. If implementation is complete but validation fails or cannot be performed, leave the validation subtask unchecked, preserve the actual evidence/result, and report the blocker. Do not mark the parent task complete until both subtasks are checked.
6. Continue with remaining tasks while respecting dependencies and the parallel-execution rules below. If implementation reveals an important ambiguity or contradiction, pause and ask. If the proposal must change materially, obtain user approval and update `proposal.md` and `tasks.md` before continuing.
7. Summarize changed files, completed and incomplete tasks, commands actually run and their results, and remaining limitations. Ask for explicit approval before Archive. Stop at this phase.



## Structural Conformance Check
- When the project has the installed checker at `.simple-spec/scripts/simple_spec_check.py`, run it against the selected change's `tasks.md`:
  ```sh
  python3 .simple-spec/scripts/simple_spec_check.py <path-to-selected-tasks.md>
  ```
- Treat a non-zero exit status as a structural failure to investigate before handing off the phase. Do not edit checkboxes or invent evidence just to make the check pass.
- The checker only inspects task IDs, dependency references/cycles, implementation and validation subtasks, and evidence recorded for completed validation subtasks. It does not execute project commands or prove implementation correctness; continue the semantic and behavioral verification required by this skill.
- If the checker is unavailable, report that structural check as unverified and continue the existing manual safeguards; do not claim it ran.

## Parallel Execution and Orchestration
- Before implementation, analyze task dependencies and identify which tasks can safely run independently.
- Tasks with dependencies must respect their defined execution order. Independent tasks may be delegated to subagents and executed in parallel when subagents are available.
- Use the main agent to orchestrate execution: assign clearly scoped tasks, provide each subagent with the relevant proposal context, requirements, and acceptance criteria, and track progress.
- Avoid parallel execution when tasks modify overlapping files, depend on shared mutable state, or could introduce integration conflicts.
- Each subagent must implement and validate its assigned task, recording results and evidence in the corresponding `tasks.md` entry. Coordinate checklist updates to avoid conflicting edits.
- The main agent is responsible for reviewing subagent results, resolving integration issues, checking that all changes fit the approved proposal, and ensuring the final validation succeeds.
- If subagents are unavailable, execute tasks sequentially without changing the approved task plan.

## Rules and constraints
- Stay within the approved proposal; do not silently change requirements or architecture.
- Do not create initial permanent specifications unless their creation is explicitly included in the approved proposal and task plan.
- Do not mark tasks complete merely because code was written. A task is complete only after both its implementation and validation subtasks are checked and supported by evidence.
- Do not hide failing checks or claim tests passed without evidence. If a relevant check cannot be run, say why and leave affected work incomplete unless its criteria can be verified another way that the proposal permits.
- Do not remove existing tests merely to make implementation pass.
- Preserve existing user changes and avoid unrelated refactoring.

## Completion criteria
The change is ready for review when every mandatory task's implementation and validation subtasks are complete, with evidence and known results for the validation. If a task is blocked, incomplete, or a relevant check could not run, explicitly report it; do not present the change as ready for Archive.

## User-facing output
In the configured language, report changed files, task status, verification commands actually run and their actual results, and remaining limitations. Ask for explicit approval before Archive. Never report unverified success.

## Clarification and approval
Ask the user what to do whenever workspace state, approval, task dependencies, scope, or a material requirement is unclear, or implementation exposes a contradiction. Obtain explicit approval for any material proposal change and for the transition to Archive. Approval to implement does not approve archiving.

