# Architecture overview

The current codebase retains the original application layout while the internal interfaces are progressively separated and tested.

| Area | Responsibility |
|---|---|
| `main.py` | Assistant orchestration and lifecycle |
| `ui.py` | Desktop UI and interaction |
| `core/` | Gemini client, speech services, prompt, and tool declarations |
| `actions/` | Browser, desktop, file, system, and developer tools |
| `memory/` | Local preferences, reminders, and memory persistence |
| `dashboard/` | Optional FastAPI remote-control dashboard |
| `config/` | Example configuration and local-only runtime credentials |

## Design direction

The intended next architecture is a typed orchestration layer with explicit permission checks between model output and side-effecting tools. Each tool should declare its required permissions, risk level, input schema, timeout, and audit event. The UI should request confirmation for high-impact actions rather than relying on model-generated natural language alone.

The existing code is not yet fully modularized to this target. This document describes the direction, not a claim that the refactor is complete.
