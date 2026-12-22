# Jarvis Architecture

**Status:** Initial proposal. Not all technology choices are decided.
**Rule:** This document becomes authoritative only after the project owner approves the relevant decisions.

## 1. Product goal

Jarvis is a modular personal AI assistant. It should provide one coherent interface to conversational AI, useful tools, memory, and task-oriented agents while preferring local execution where practical.

The system must remain understandable and maintainable. Modularity is a means to isolate responsibilities and allow replacement, not an excuse to create dozens of tiny services.

## 2. Architectural principles

1. **Local-first, not local-only:** prefer local models and local storage when they meet the requirements; allow explicitly configured external providers.
2. **Provider independence:** application logic must not depend directly on one model vendor or runtime.
3. **Explicit boundaries:** core orchestration, agents, providers, memory, tools, and interface have separate responsibilities.
4. **Permission-aware tools:** tools declare what they can access and do. Sensitive or destructive actions require explicit authorization.
5. **Observable execution:** requests, tool calls, errors, and agent handoffs should be traceable without logging secrets or unnecessary personal data.
6. **Testability:** components should be testable independently, with provider and tool interfaces that can be mocked.
7. **Incremental delivery:** build a small working vertical slice before adding complex agent coordination.

## 3. Logical components

### Core
Owns application lifecycle, request routing, orchestration, shared types, configuration loading, and error handling. It coordinates components but should not contain provider-specific or UI-specific implementation details.

### Agents
Contains task-focused agents with narrow responsibilities. Each agent has a defined input, output, tool permissions, and success criteria. Agent-to-agent delegation must be explicit, bounded, and observable. Do not create autonomous loops without limits.

### Model providers
Provides a common interface for model runtimes and services. Candidate integrations may include local runtimes and external APIs, but no provider is mandatory until requirements and cost/privacy trade-offs are reviewed.

### Memory
Separates short-lived conversation context from persistent user-approved memory and application knowledge. Define retention, deletion, data location, and access rules before implementing persistent personal memory. Never store secrets as memory.

### Tools
Contains integrations and callable capabilities. Each tool must document its purpose, input/output contract, required permissions, side effects, and failure modes. Read-only operations should be distinguishable from writes and destructive actions.

### Interface
Provides the user-facing interaction layer. Keep presentation logic separate from orchestration and business rules. The first interface is an open decision.

### Configuration
Holds validated configuration schemas and safe defaults. Secrets are supplied at runtime through environment variables or an appropriate secret store, never committed.

### Tests
Contains unit, integration, and end-to-end tests. Tests should verify behavior and permission boundaries, not implementation details unnecessarily.

## 4. Proposed repository layout

```text
Jarvis/
├── AGENTS.md
├── README.md
├── .gitignore
├── docs/
│   ├── ARCHITECTURE.md
│   ├── ROADMAP.md
│   └── WORKFLOW.md
├── core/
├── agents/
├── providers/
├── memory/
├── tools/
├── interface/
├── config/
└── tests/
```

This is a logical starting layout, not a requirement to keep empty directories forever. The implementation language and framework remain undecided.

## 5. Initial end-to-end flow

1. The interface receives a user request.
2. Core validates the request and creates a bounded execution context.
3. Core selects a model provider and, if needed, a specific agent.
4. The agent requests tools through declared interfaces and permission checks.
5. Tool results are returned in a structured form.
6. Core assembles the response and returns it to the interface.
7. Memory is updated only according to explicit retention and consent rules.

## 6. Decisions still required

Do not silently decide these:
- Primary language and runtime.
- Desktop, web, terminal, or multi-interface first release.
- Local model runtime and supported provider interface.
- External model providers and spending limits.
- Memory storage technology, retention, and deletion behavior.
- Agent execution model and concurrency limits.
- Authentication and local permission model.
- Packaging, installation, and update strategy.

### Choices in the first version (pending owner review)

- Model: Gemma 4 E2B via local Ollama (owner's tentative choice).
- Interface: local web dashboard (owner's choice), bound to 127.0.0.1.
- Language: Python 3.10+, standard library only; plain HTML/JS.
- Speech: input transcribed by the model, output via local browser voices.
- Tools: file list/read/open inside one folder, current time. No writes or deletes.
- Memory: in-process conversation only.

## 7. First milestone

Build a minimal vertical slice only after the decisions above are narrowed:
- Start the application.
- Accept one user message.
- Send it through one provider adapter.
- Return a response.
- Handle provider errors and missing configuration clearly.
- Include automated tests and setup documentation.

Do not implement multi-agent orchestration, long-term memory, or broad tool access before this baseline works.
