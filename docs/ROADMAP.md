# Jarvis Roadmap

## Phase 0: Foundation
- [x] Create repository guidance and initial architecture.
- [x] Choose Python 3.11+ for the first implementation.
- [x] Choose terminal CLI as the first interface.
- [x] Add an Ollama chat adapter and environment configuration.
- [x] Add initial automated tests.
- [ ] Run and verify the first version on the owner's machine.

## Phase 1: Reliable assistant
- [ ] Add a formal provider protocol and provider-level tests.
- [ ] Improve structured error reporting and logging.
- [ ] Add CI for automated tests.
- [ ] Add streaming responses if useful.
- [ ] Improve conversation context management.

## Phase 2: Controlled tools
- [ ] Define tool contracts and permission model.
- [ ] Add a small number of useful, low-risk tools.
- [ ] Add execution traces and failure handling.

## Phase 3: Memory
- [ ] Define user control, retention, export, and deletion requirements.
- [ ] Separate temporary context from persistent memory.
- [ ] Implement memory only after approval of the data model.

## Phase 4: Agents and interface
- [ ] Add task-focused agents with explicit boundaries.
- [ ] Add bounded delegation and execution limits.
- [ ] Build a graphical interface based on confirmed requirements.
- [ ] Add integration and end-to-end tests.

## Phase 5: Hardening
- [ ] Review privacy, permissions, and secret handling.
- [ ] Improve reliability, packaging, and installation.
- [ ] Document maintenance and recovery procedures.
