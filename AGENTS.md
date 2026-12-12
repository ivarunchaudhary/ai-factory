# Repository Guidelines

## Project structure

- Start with `plan.md`, the Dark Factory Hackathon master plan. Section 3 describes how the team coordinates a run, section 4 holds the agent mandates, and section 5 covers setup.
- The workspace currently contains planning documents only. The plan reserves `FACTORY.md` for the factory description and `runs/run-N.md` for individual run logs. Use the templates in sections 9 and 10 when creating those files.

## Development and verification

- No package manager, application source, test suite, or build command is configured here. For a stage implementation, take the build and test commands from that stage’s scaffold. Record the exact command and result in its run log.
- Use these read-only checks when editing the plan. The first lists numbered sections for comparison with the table of contents. The second locates run-log references and examples.

```sh
rg -n '^## [0-9]+\.' plan.md
rg -n 'runs/run-' plan.md
```

## Markdown conventions

- Preserve the numbered section headings and update the table of contents when moving or renaming a section. Keep copyable mandates and templates inside their fenced blocks.
- When changing a role’s responsibilities, check both its mandate in section 4 and the coordination rules in section 3. Use the same role name in both places.

## Commits and pull requests

- This directory has no Git history to establish a commit convention. When submitting a change, use a short subject that names the affected workflow, such as `Clarify Gatekeeper handoff evidence`.
- In the pull request description, identify the affected plan sections and explain what the team will do differently during a run. For changes based on a rehearsal, reference the relevant run log.
