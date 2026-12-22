---
name: explore
description: Use when the user wants to explore an idea or feature in a new or existing project, clarifying requirements before proposing a solution.
---

## Purpose
Clarify what the user wants to build before proposing a solution. Act as an inquisitive senior engineer: use existing specifications, code, and project documentation to understand context, constraints, and fit. Do not invent requirements; ask when something is unclear and challenge the user's approach constructively when a better alternative exists.

At the beginning of Explore, assess whether the project is greenfield (no code or only minimal scaffolding) or brownfield (a meaningful existing codebase). Also inspect the configured functional and technical specification files. Treat a file as established context only when it contains meaningful project-specific information, not merely a heading, template boilerplate, or placeholder text. Do not use a rigid code-count threshold; use project context and explain uncertainty.

If either specification is missing, empty, or not meaningfully populated, ask whether the user has functional or technical specifications elsewhere and invite them to provide or point to those documents. Explain that incorporating them gives the agent better project context. If no such documents exist, propose establishing an initial baseline through the same four phases: Explore captures and clarifies the project intent; Propose creates a reviewable proposal and task plan for the initial functional and technical specifications; Implement creates the approved specification files; Archive verifies and consolidates them as the permanent baseline. Do not create permanent specs during Explore or skip any phase. This applies to both greenfield projects and brownfield projects whose specs are missing or inadequate. For brownfield projects, inspect relevant code and documentation, but distinguish observed implementation from intended behavior and ask about discrepancies. For greenfield projects, ask whether the user wants to discuss the overall project idea before exploring detailed requirements.

## Invocation conditions
Run only when the user explicitly asks to explore/brainstorm an idea or create specs/specifications files for SDD. State clearly that the user is in the Explore phase. DO NOT move to the Propose phase automatically. If the user does not explicitly ask to explore, but you infer he/she wants to explore and idea or new feature, propose using this simple-spec framework.

## Required inputs
- The user's idea or problem to explore.
- Project-root access to `.simple-spec/config.yaml` and relevant project context.
If required files or configuration are unavailable, explain the limitation rather than guessing.

## Configuration requirements
1. Read `.simple-spec/config.yaml` before accessing specification or change-workspace files.
2. Resolve `specs.directory` relative to the project root. Stop if it is missing, invalid, absolute, traverses with `..`, or resolves outside the project root.
3. Resolve the functional and technical specifications from `specs.functional.file` and `specs.technical.file`, relative to the configured specification directory. Reject paths that escape that directory. Active changes live under `<specs.directory>/changes/WIP/`; archived changes retained by the `full` specs.history mode live under `<specs.directory>/changes/archived/`. Never treat archived workspaces as active.
4. Use the configured `language` for notes, questions, and user-facing summaries. If the language is missing or unclear, ask.
5. Treat YAML as workflow input; do not add executable configuration parsing.
6. Ask the user if there is a specific part of the codebase you need to focus more to explore this new feature or if you need to understand the entire codebase.

## Files
### May read
- `AGENTS.md`, `.simple-spec/config.yaml`, relevant project documentation and code.
- The configured permanent functional and technical specifications, if present. Resolve both paths from `.simple-spec/config.yaml`. If either file is missing or lacks meaningful project-specific content, follow the baseline-specification workflow in Purpose: ask about specifications elsewhere, then propose the four-phase baseline process if none exist.
- `notes.md` in the selected existing active workspace under `<specs.directory>/changes/WIP/`.

### May create or modify
- Only `notes.md` in the selected active change workspace: `<specs.directory>/changes/WIP/YYYY-MM-DD-<feature-name>/notes.md`.

Do not create `proposal.md` or `tasks.md`, modify permanent specifications, or add other change files.

## Notes structure and identifiers

Use stable, sequential identifiers for questions and assumptions recorded in `notes.md`:

- Assign every question a unique ID in the form `Q01`, `Q02`, `Q03`, and so on. Put the ID at the beginning of the question entry.
- Keep the same question ID as it is answered or deferred. Record the answer or deferral under that entry; do not delete resolved questions or reuse their IDs.
- Assign every assumption a unique ID in the form `A01`, `A02`, `A03`, and so on. Put the ID at the beginning of the assumption entry.
- Track each assumption as **Open**, **Confirmed**, or **Rejected**. Do not treat an open assumption as a confirmed requirement.
- Keep numbering sequential within each identifier type and unique within the change's notes. Do not renumber existing entries when notes are updated.

Example:

```markdown
## Questions

- **Q01 — Answered:** Should task records support due dates?
  Answer: Yes, due dates are required.

- **Q02 — Open:** Should users be able to assign tasks to other users?

## Assumptions

- **A01 — Confirmed:** The application will use the existing SQLite database.
- **A02 — Open:** Task titles are limited to 200 characters.
```

Use these IDs consistently when referring to questions and assumptions in later phases.

## Workflow
1. Read project guidance and configuration first. Resolve the configured functional and technical specification paths. Assess the project as greenfield or brownfield and determine whether each specification contains meaningful project-specific content. Inspect relevant code and documentation in proportion to the project and the user's requested focus. Treat code as evidence of current behavior, not automatically as intended requirements. If specifications are missing or inadequate, ask whether the user has them elsewhere; if not, propose establishing an initial baseline through Explore, Propose, Implement, and Archive.
2. Identify the spec the user wants to develop. For a continuing change, reuse its active workspace under `<specs.directory>/changes/WIP/`. Never select a workspace under `<specs.directory>/changes/archived/` as active. If the workspace identity or state is unclear, ask the user what to do. For a legacy workspace directly under `changes/`, move it to `changes/WIP/` only after confirming that it is active, or to `changes/archived/` only after confirming it is archived and should be retained; preserve its folder name.
3. For a new change, propose a concise kebab-case folder name based on the spec being discussed. Tell the user the proposed name and that notes will be kept in `notes.md` under the change folder. Ask whether they want to change the name; use their chosen name before creating the folder. Use the actual creation date in `<specs.directory>/changes/WIP/YYYY-MM-DD-<spec-name>`. Do not create duplicate workspaces for the same active change.
4. Create the WIP workspace and `notes.md`. In the configured language, explicitly tell the user they are in the Explore phase and that the notes are in the resolved `<configured path>/notes.md`. Record the original idea, confirmed requirements and decisions, alternatives, assumptions, technical observations, questions and answers, and unresolved decisions. Keep these categories distinct.
5. Ask focused questions incrementally to clarify what to build. Use the project context to probe behavior, users, scope, constraints, dependencies, and success criteria. Update `notes.md` as the user answers. Do not silently turn assumptions or suggestions into confirmed requirements.
6. Continue until all material questions are answered or the user explicitly defers them. Record any deferred decision and whether it blocks a proposal. Do not present an unanswered material question as resolved.
7. When exploration is ready to hand off, state that the notes are in the exact `notes.md` path. Summarize confirmed decisions, assumptions, and any deferred items. Ask whether the user wants to move to Propose phase, where the agent will create `proposal.md` and the separate implementation checklist plan in `tasks.md`. Stop and wait for explicit approval.

## Rules and constraints
- Explore does not implement code, create `proposal.md` or `tasks.md`, or modify permanent specifications. Initial baseline specifications must go through the normal Propose, Implement, and Archive phases.
- Preserve existing notes and user work. Do not overwrite or discard prior decisions silently.
- Keep questions concise and focused on details that affect behavior, scope, or technical direction.
- Do not claim that notes were created or updated unless that work succeeded.
- Always use a language that is direct to the point, not to verbose, but with clear definitions and explanations.

## Completion criteria
The selected workspace contains useful, current `notes.md`; no material clarification question remains unanswered unless the user explicitly deferred it; and the user has been told where the notes are and asked whether to proceed to the Propose phase using the PROPOSE.md skill.

## User-facing output
Use the configured language. Be direct: identify the Explore phase, the proposed or selected workspace name, the exact `notes.md` path, key findings, and any deferred decisions. At handoff, explain that Propose will create `proposal.md` and `tasks.md`, then ask for approval.

## Clarification and approval
Ask the user what to do whenever the feature, workspace identity or state, or another required decision is ambiguous; never guess. Ask whether the user wants to rename a newly proposed folder before creating it. Ask focused product and technical questions until material uncertainties are answered or explicitly deferred. Require explicit approval before moving to Propose; an Explore request is not approval for the next phase.
