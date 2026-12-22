# Development Workflow

## Roles

- **Project owner:** sets product priorities, approves architecture decisions, and authorizes sensitive or destructive changes.
- **ChatGPT:** project planning, architecture review, task breakdown, technical review, and validation of proposed changes.
- **OpenCode:** repository inspection, implementation, cleanup, tests, and technical documentation.
- **GitHub:** source of truth for code, issues, branches, pull requests, and project history.

## Standard task cycle

1. Define one concrete outcome and acceptance criteria.
2. Review the current repository and relevant decisions.
3. Create or select a focused task.
4. OpenCode proposes the files and approach before making non-trivial changes.
5. Implement on a feature branch.
6. Run formatting, linting, type checks, and tests that are actually configured.
7. Review the diff and remove only task-related dead code or temporary artifacts.
8. Update documentation.
9. Summarize implementation, validation, and risks.
10. Review the result before merging into the default branch.

## Cleanup policy

Cleanup is continuous but controlled. OpenCode should keep touched code tidy during each task. A dedicated cleanup task may be used for broader refactoring, but it must define scope and preserve behavior through tests. Never use blanket deletion, automatic mass-renaming, or broad rewrites without review.

## Git policy

- Use feature branches for implementation.
- Keep changes small and reviewable.
- Prefer pull requests for merging.
- Do not force-push or overwrite unrelated work.
- Do not commit secrets, local databases, caches, build outputs, or machine-specific configuration.
- The default branch should remain in a working state.

## Definition of done

A task is done only when:
- Acceptance criteria are met.
- Relevant tests pass, or unavailable checks are explicitly reported.
- No known unrelated changes are included.
- Documentation is updated where needed.
- The final report lists changed files, commands run, results, and remaining risks.
