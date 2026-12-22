# Jarvis Architecture

**Status:** Version 0.1 foundation implemented. Further architecture remains incremental.

## 1. Product goal

Jarvis is a modular personal AI assistant. It provides one coherent interface to conversational AI, useful tools, memory, and task-oriented agents while preferring local execution where practical.

## 2. Current technology decisions

- **Language:** Python 3.11+
- **Initial interface:** terminal CLI
- **Initial model runtime:** Ollama
- **Dependencies:** Python standard library only at runtime
- **Tests:** Python `unittest`
- **Packaging:** `pyproject.toml`, editable installation supported

These choices define the first working slice, not an irreversible limit on future interfaces or providers.

## 3. Current implementation (v0.1)

- `src/jarvis/cli.py`: terminal conversation loop and in-memory message history.
- `src/jarvis/config.py`: validated environment-based configuration.
- `src/jarvis/providers/ollama.py`: HTTP adapter for Ollama's chat API.
- `tests/`: initial configuration and provider tests.

The CLI supports `/exit` and `/reset`. Conversation history is held in process memory only and is discarded when the application exits.

## 4. Planned logical components

### Core
Owns application lifecycle, request routing, orchestration, shared types, configuration loading, and error handling.

### Agents
Task-focused agents with narrow responsibilities, defined inputs/outputs, tool permissions, and success criteria. Delegation must be explicit, bounded, and observable.

### Model providers
A common interface for local model runtimes and external services. Provider-specific details must remain behind adapters.

### Memory
Separates short-lived conversation context from persistent, user-approved memory. Define retention, deletion, and data-location rules before persistent personal memory is implemented.

### Tools
Callable capabilities with documented inputs, outputs, permissions, side effects, and failure modes. Destructive actions require explicit authorization.

### Interface
User-facing interaction layer. Presentation logic stays separate from orchestration and business rules.

## 5. Principles

1. **Local-first:** prefer local models and local data processing when practical.
2. **Provider independence:** application logic should not depend directly on one model vendor.
3. **Permission-aware tools:** tools declare what they can access and do.
4. **Observable execution:** errors and tool calls should be traceable without logging secrets.
5. **Testability:** components should be independently testable.
6. **Incremental delivery:** build a working vertical slice before complex agent coordination.

## 6. Next milestone

- Add a provider interface and a second provider only when required.
- Add structured logging and stronger integration tests.
- Define tool permissions before adding tools.
- Decide persistent-memory requirements before implementing storage.
- Select the target GUI only after the CLI baseline is validated.

Do not implement autonomous agent loops or broad filesystem/shell access without bounded execution and explicit permission controls.
