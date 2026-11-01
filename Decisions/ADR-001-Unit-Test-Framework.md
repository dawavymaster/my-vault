---
title: "ADR-001: Unit Test Framework"
created: 2026-11-02
type: reference
status: draft
adr_status: proposed
supersedes:
tags:
  - decision
  - adr
  - testing
---

# ADR-001: Unit Test Framework

## Context
New features must ship with tests ([[CLAUDE#19. Testing Requirement]]), but [[System/Tech-Stack]] lists no test framework.

## Decision Drivers
- Works with strict Luau and Roblox APIs
- Actively maintained
- Supports mocks and fake timers
- Can run headless later (CI)

### Options Considered
| Option | Pros | Cons |
|---|---|---|
| Jest-Lua | Maintained by Roblox; mocks, fake timers, snapshots | Extra dependency; needs Rojo/Wally or manual install |
| TestEZ | Simple | Archived, no mocking |
| Custom runner | No dependency | Maintenance cost, no tooling |

## Chosen Option
**Jest-Lua** (pending user approval).

## Consequences
- **Positive:** standard Jest API, built-in mocking.
- **Negative / trade-offs:** needs install tooling (Rojo/Wally, currently 🟡).
- **Follow-up:** on approval, set `adr_status: accepted`, mark ✅ in [[System/Tech-Stack]], add `tests/` mapping to `default.project.json`.

## Related
- [[Testing/TDD-Standards]]
