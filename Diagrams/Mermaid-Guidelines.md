---
title: Mermaid Guidelines
created: 2026-11-02
tags:
  - diagrams
  - mermaid
  - workflow
type: system
status: active
---

# Mermaid Guidelines

## TL;DR
- Draw a Mermaid diagram **before** coding any complex system (3+ states, real-time loops, client↔server, branching on failure).
- Every node maps to code; show failure paths and cleanup points.

> [!important] Rule
> Whenever designing a complex system (like factory automation loops or UI state machines), write a Mermaid.js flowchart in a markdown code block first to map the logic visually before writing any Luau code.

## 1. When It Applies
A system is **complex** if it has any of these:
- 3 or more states, or transitions triggered by events or timers
- A loop that runs over real time (production, timers, autosave, AI ticks)
- Client ↔ server messages (remotes) or more than one Service or Controller involved
- Branches on player input, resources or failure (retry, rollback)

Simple one-step changes (a constant, a rename, a single getter) don't need a diagram.

## 2. Procedure
1. Draw the diagram **first**: in the design note, in a `References/` note, or in the reply if no note exists.
2. Every node maps to code: a state, a function or a remote. Label edges with the **event or condition** that causes them.
3. Show the **failure paths** (insufficient resources, invalid input, data not loaded) and the **cleanup** points ([[Memory-Management]]).
4. Mark which side owns each node: `S:` server Service, `C:` client Controller ([[Luau-Architecture]]). Validation sits on the server side ([[Security-Standards]]).
5. Only then write the Luau, using the same names as the node labels. If the code ends up different, update the diagram in the same task.

## 3. Diagram Types
| Use | Mermaid type |
|---|---|
| Loops, pipelines, request flow | `flowchart LR` / `TB` |
| UI screens, entity states | `stateDiagram-v2` |
| Client ↔ server message order | `sequenceDiagram` |
| Data shapes (profile schema) | `classDiagram` |

Style: at most ~15 nodes per diagram (split larger systems), IDs in PascalCase, labels in plain words, no colors needed.

## 4. Examples
**Factory automation loop: Refinery passive production** ([[Island-Tiers]])
```mermaid
flowchart LR
  Tick[S: Production tick every 60s] --> HasInput{Raw input > 0?}
  HasInput -->|no| Idle[S: Idle] --> Tick
  HasInput -->|yes| Cap{Storage < 8h cap?}
  Cap -->|no| Full[S: Pause, flag Full] --> Tick
  Cap -->|yes| Convert[S: Consume raw, add refined] --> Dirty[S: Mark profile dirty] --> Tick
  Dirty -. autosave .-> Save[(DataStore)]
```

**UI state machine: crew panel** (`CrewController`)
```mermaid
stateDiagram-v2
  [*] --> Closed
  Closed --> Open: key C
  Open --> Closed: key C / Close
  Open --> Inviting: Invite clicked
  Inviting --> Open: CrewStateChanged / timeout
  Closed --> Prompt: CrewInviteReceived
  Open --> Prompt: CrewInviteReceived
  Prompt --> Open: Accept / Decline
```

---

## Related
- [[Luau-Architecture]] · [[Security-Standards]] · [[Memory-Management]]
- [[Validation-Loop]] · [[Video-Breakdown-Template]]
