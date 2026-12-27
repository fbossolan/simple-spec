# Lightweight conformance check

The validator is intentionally narrow: it checks the structure of a selected
`tasks.md` file and never executes commands written in Markdown.

Run it from the repository root:

```sh
python3 scripts/simple_spec_check.py path/to/changes/WIP/<change>/tasks.md
```

A successful structural check prints `PASS` and an explicit `UNVERIFIED`
notice. It does not run project tests, inspect application behavior, or prove
that implementation satisfies requirements. Those remain the responsibility
of the Implement and Archive workflows.

The first version checks unique task IDs, dependency references and cycles,
the presence of implementation and validation subtasks, and evidence recorded
for completed validation subtasks.
