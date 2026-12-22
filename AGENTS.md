# Agent Instructions for Jarvis

These instructions apply to the entire repository and are intended for OpenCode and other coding agents.

## Role

Act as the implementation engineer. Follow the architecture and workflow in `docs/ARCHITECTURE.md`, `docs/WORKFLOW.md`, and the current task description. Do not silently make major product or architecture decisions.

## Mandatory workflow

Before changing anything:
1. Read this file and the relevant documentation.
2. Inspect the repository, current branch, recent changes, and existing implementation.
3. Identify the smallest coherent change that satisfies the task.
4. Check whether the task conflicts with existing behavior or documented decisions.
5. If a necessary decision is missing or requirements conflict, stop and report the issue instead of inventing a direction.

For each implementation task:
1. State the intended change and files likely to be affected.
2. Implement in small, logically grouped steps.
3. Add or update tests for changed behavior.
4. Run the available formatter, linter, type checker, and relevant tests. If a tool is not configured, do not pretend it ran.
5. Review the diff for bugs, dead code, accidental scope creep, secrets, debug output, and unrelated changes.
6. Update documentation when behavior, setup, interfaces, or architecture changes.
7. Report what changed, checks run, results, and remaining risks.

## Continuous cleanup

Keep the project clean as part of every task, not as a reason for uncontrolled refactoring:
- Remove only clearly obsolete code, unused imports, abandoned temporary files, duplicate logic, and dead comments that are directly related to the task.
- Keep naming, formatting, file placement, and module boundaries consistent with the existing project.
- Prefer improving the touched area over sweeping unrelated areas.
- Do not delete files, rewrite history, discard user changes, or perform destructive cleanup without explicit approval.
- Do not add dependencies unless they are justified and documented.
- Never hide failing tests, weaken assertions just to make tests pass, or claim checks passed when they were not run.
- Do not create speculative abstractions or placeholder implementations merely to make the architecture look complete.

## Safety and secrets

- Never commit API keys, tokens, passwords, private keys, personal data, or local environment files.
- Use environment variables and a documented example file for configuration where appropriate.
- Treat tool execution, shell commands, file access, and external services as permission-sensitive.
- Ask before introducing network access, telemetry, paid services, destructive operations, or broad permission changes.
- Do not execute untrusted downloaded code.

## Git discipline

- Work on a dedicated feature branch unless the user explicitly requests otherwise.
- Do not force-push, amend shared commits, or push directly to the default branch without explicit approval.
- Keep commits small and descriptive when asked to commit.
- Never overwrite unrelated user work.
- Before finishing, inspect the final diff and working tree.

## Completion report

Use this format:
- **Implemented:** concise list.
- **Files changed:** paths.
- **Validation:** exact commands and pass/fail/not-run status.
- **Cleanup:** what was safely removed or standardized.
- **Risks / next steps:** unresolved issues only.
