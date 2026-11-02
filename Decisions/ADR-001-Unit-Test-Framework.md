---
title: "ADR-001: Unit Test Framework"
created: 2026-11-02
type: reference
status: active
adr_status: accepted
supersedes:
tags:
  - decision
  - adr
  - testing
---

# ADR-001: Unit Test Framework

## TL;DR
- Accepted: **Jest-Lua** (Roblox-maintained, mocks, fake timers, can run headless).
- Rejected: TestEZ (archived, no mocks) and a custom runner (maintenance cost).

## Context
New features must ship with tests ([[System/Engineering-Rules#19. Testing Requirement]]), but [[System/Tech-Stack]] lists no test framework.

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
**Jest-Lua**. Accepted by the user 2026-11-02.

## Consequences
- **Positive:** standard Jest API, built-in mocking.
- **Negative / trade-offs:** needs install tooling (Rojo/Wally, currently 🟡).
- **Follow-up:** done 2026-11-02: `adr_status: accepted`, ✅ in [[System/Tech-Stack]], `tests/` → `ServerStorage.Tests`, `wally.toml` dev-deps → `ServerStorage.DevPackages`. Install pending tooling (`T-039`).

## Related
- [[Testing/TDD-Standards]]

## LihFolk References
- [[Automated Testing with TestEZ and Jest-Lua]]
- [[Testing Strategies and Frameworks]]
