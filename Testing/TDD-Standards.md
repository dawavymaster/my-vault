---
title: TDD Standards
created: 2026-11-02
type: system
status: active
tags:
  - system
  - testing
  - luau
---

# TDD Standards

## TL;DR
- Jest-Lua only (TestEZ banned); installed via Wally into `ServerStorage.DevPackages`.
- `tests/` mirrors `src/` with one `.spec.luau` per module, mapped to `ServerStorage.Tests`.
- Structure: `describe(Module)` → `describe(method)` → `it(behaviour)`.

Unit testing rules for all Luau in `src/`. Enforced by [[System/Engineering-Rules#19. Testing Requirement]].

## 1. Framework
| Item | Choice | Status |
|---|---|---|
| Test framework | **Jest-Lua** (`jsdotlua/jest-lua`, Roblox's Luau port of Jest) | ✅ accepted ([[Decisions/ADR-001-Unit-Test-Framework]]) |
| Runner | Studio via MCP (`execute_luau`) now; `run-in-roblox` / Open Cloud Luau Execution in CI later | 🟡 |
| Assertions | Jest `expect` matchers only | ✅ |

TestEZ is archived and must not be used. Jest-Lua installs via Wally into `ServerStorage.DevPackages` (never replicated). Running needs Studio FFlag `EnableLoadModule` = true.

## 2. File Layout
- Tests live in `tests/`, mirroring `src/`: `src/shared/EconomyManager.luau` → `tests/shared/EconomyManager.spec.luau`.
- `tests/` maps to `ServerStorage.Tests` (never replicated, never shipped to clients).
- One `.spec.luau` per module; file starts with `--!strict`.
- Structure: `describe("<Module>")` → `describe("<method>")` → `it("<expected behaviour>")`.
- Specs import globals from `ServerStorage.DevPackages.JestGlobals`. Run the suite with `tests/JestRunner.luau` (Studio MCP `execute_luau`: `require(game.ServerStorage.Tests.JestRunner)()`).
- Module-global state (e.g. `EconomyManager` material registry) uses `Spec_`-prefixed ids so specs never collide with real data.

## 3. TDD Cycle
1. **Red:** write a failing test for the next behaviour.
2. **Green:** write the minimum code to pass.
3. **Refactor:** clean up with tests still green.
4. Run the suite as part of [[Workflows/Validation-Loop]]; never commit with failing tests.

## 4. Coverage Expectations
| Code | Minimum |
|---|---|
| Economy, currency, inventory, DataStore, progression | **100% of public methods**, every error branch |
| Remote handlers (server) | Every validation rejection case ([[System/Security-Standards]]) |
| Other Services / shared modules | 80% of public methods |
| Controllers (client UI) | Logic extracted into pure functions and tested; UI wiring checked in [[QA/Playtest-Checklist]] |

- Every fixed bug gets a regression test named after its [[QA/Bug-Tracker]] entry.
- Test behaviour through public methods, not private fields.

## 5. Mocking Protocols
1. **Never touch live services in unit tests.** No real `DataStoreService`, `MemoryStoreService`, `HttpService`, `MarketplaceService`, or `MessagingService` calls.
2. **Inject dependencies.** Services receive external services through `Init(deps)` or the constructor, so tests can pass fakes. Never `game:GetService()` inside methods that need mocking; resolve once and allow override.
3. **Fakes live in `tests/mocks/`** (`FakeDataStore.luau`, `FakeHttpService.luau`, `FakePlayer.luau`), typed to match the real API surface used.
4. Use `jest.fn()` for call assertions; reset with `jest.resetAllMocks()` in `beforeEach`.
5. **Time:** no real `task.wait` in tests; inject a clock or use Jest fake timers.
6. **Players:** use `FakePlayer` tables (`UserId`, `Name`), never real `Player` instances.
7. Clean up every connection a test creates (Maid, [[System/Memory-Management]]).
8. Tests must be deterministic: seed `Random.new(seed)`, no order dependence.

## 6. Definition of Done (new feature)
- [ ] `.spec.luau` exists for each new/changed module
- [ ] Coverage minimums in §4 met
- [ ] External services mocked per §5
- [ ] Suite passes in [[Workflows/Validation-Loop]]

## Related
- [[System/Tech-Stack]] · [[System/Luau-Architecture]] · [[QA/Bug-Tracker]]

## LihFolk References
- [[Automated Testing with TestEZ and Jest-Lua]]
- [[Testing Time-Based Features with a Controllable Clock]]
- [[Save Migration Tests - Fixture Saves and Golden Files]]
