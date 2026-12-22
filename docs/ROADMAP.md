# Jarvis Roadmap

This roadmap is provisional. Priorities may change after product and technology decisions are approved.

## Phase 0: Foundation
- [x] Create repository and project guidance.
- [x] Define initial logical architecture.
- [ ] Decide first-release use cases and non-goals.
- [ ] Select language, runtime, and first interface.
- [ ] Define provider and configuration contracts.

## Phase 1: Minimal working assistant
- [ ] Establish project tooling and reproducible setup.
- [ ] Implement application entry point and configuration validation.
- [ ] Implement one model-provider adapter.
- [ ] Implement a basic request/response flow.
- [ ] Add error handling, logging, and automated tests.

## Phase 2: Controlled tools
- [ ] Define tool contract and permission model.
- [ ] Add a small number of useful, low-risk tools.
- [ ] Add audit-friendly execution traces and failure handling.

## Phase 3: Memory
- [ ] Define user control, retention, export, and deletion requirements.
- [ ] Separate temporary context from persistent memory.
- [ ] Implement and test memory only after approval of the data model.

## Phase 4: Agents and interface
- [ ] Add task-focused agents with explicit boundaries.
- [ ] Add bounded delegation and execution limits.
- [ ] Build the chosen user interface.
- [ ] Add integration and end-to-end tests.

## Phase 5: Hardening
- [ ] Review privacy, permissions, and secret handling.
- [ ] Improve reliability, packaging, and installation.
- [ ] Document maintenance and recovery procedures.
