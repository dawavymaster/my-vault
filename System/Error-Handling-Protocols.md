---
title: Error Handling Protocols
created: 2026-11-02
type: system
status: active
tags:
  - system
  - errors
  - logging
  - luau
---

# Error Handling Protocols

## TL;DR
- Wrap every yielding/external call in `pcall`/`xpcall` (with `debug.traceback` when logging); never swallow errors.
- Custom error codes with a `Result` type, plus a structured JSON log format with severity levels.

Strict rules for exceptions, error codes and logs in all Luau. Enforced by [[System/Engineering-Rules#20. Error Handling]].

## 1. Exception Handling Rules
1. **Wrap every yielding or external call** in `pcall`/`xpcall`: DataStore, MemoryStore, HttpService ([[Integrations/API-Standards]]), MarketplaceService, `require` of optional modules, and player-supplied data parsing.
2. **Use `xpcall` with `debug.traceback`** when the failure must be logged, so the trace is kept.
3. **Never swallow errors.** Every caught failure is logged (§3) or returned as a `Result`; empty `pcall` handlers are forbidden.
4. **Return, don't throw, across module boundaries.** Public Service methods return a `Result`:
   ```lua
   export type Result<T> = { ok: true, value: T } | { ok: false, code: ErrorCode, message: string }
   ```
   `error()` is only for programmer bugs (bad arguments from server code, broken invariants), never for expected failures.
5. **Fail safe.** On failure, leave state unchanged: no partial currency grants, no half-saved data ([[System/DataStore-Protocol]]).
6. **Remote handlers never error to the client.** Validate, `pcall` the work, return a generic failure code; detail stays server-side ([[System/Security-Standards]]).
7. **Retries** only for transient codes (§2 `retryable`), with backoff; never retry validation failures.
8. Never `error()` inside `PlayerRemoving` or `BindToClose` handlers.

## 2. Custom Error Codes
Format: `<DOMAIN>_<NNN>`, defined once in `src/shared/ErrorCodes.luau` (codes and generic messages only, no secrets).

| Domain | Range | Area |
|---|---|---|
| `GEN` | 000–099 | General / unknown |
| `NET` | 100–199 | Remotes, validation, rate limits |
| `DATA` | 200–299 | DataStore / MemoryStore |
| `ECO` | 300–399 | Currency, trading, inventory |
| `PROG` | 400–499 | Progression, tiers, XP |
| `HTTP` | 500–599 | External APIs |
| `AUTH` | 600–699 | Permissions, ownership |

Examples:
| Code | Severity | Retryable | Meaning |
|---|---|---|---|
| `NET_101` | WARN | no | Invalid remote arguments |
| `NET_102` | WARN | no | Rate limit exceeded |
| `DATA_201` | ERROR | yes | DataStore request failed |
| `DATA_202` | CRITICAL | no | Session lock conflict |
| `ECO_301` | WARN | no | Insufficient funds |
| `HTTP_501` | ERROR | yes | External API 5xx / timeout |
| `GEN_000` | ERROR | no | Unknown error (fallback; auto-applied to WARN+ logs without a code) |
| `GEN_001` | ERROR | no | Invalid internal argument |
| `PROG_401` | WARN | no | Tier requirements not met |
| `PROG_402` | WARN | no | Already at maximum tier |
| `AUTH_601` | WARN | no | Permission denied |

- Codes are never reused or renumbered; deprecated codes stay listed.
- Adding a code: add it to `ErrorCodes.luau` and this table in the same task.

## 3. Structured Log Format
All logs go through one shared `Logger` module; no bare `print`/`warn` in committed code.

Every entry is one JSON line (`HttpService:JSONEncode`):
```json
{
  "ts": "2026-11-02T14:03:22.418Z",
  "level": "ERROR",
  "code": "DATA_201",
  "msg": "Save failed",
  "module": "ProgressionService",
  "fn": "SaveProfile",
  "context": { "userId": 123456, "attempt": 2, "jobId": "a1b2c3" },
  "trace": "ServerScriptService.ProgressionService:88 function SaveProfile\n..."
}
```

| Field | Rule |
|---|---|
| `ts` | `DateTime.now():ToIsoDate()` (UTC, ISO 8601) |
| `level` | `DEBUG` · `INFO` · `WARN` · `ERROR` · `CRITICAL` |
| `code` | Required for `WARN` and above |
| `module` / `fn` | Source of the log |
| `context` | Flat key-values: `userId`, `jobId` (`game.JobId`), `placeVersion`, request ids. Never secrets, tokens or chat text |
| `trace` | `debug.traceback()` for `ERROR` and `CRITICAL` |

### Severity levels
| Level | Use | Output |
|---|---|---|
| `DEBUG` | Dev detail | Studio only (`RunService:IsStudio()`) |
| `INFO` | Normal events (join, save ok) | `print` |
| `WARN` | Expected failures, bad client input | `warn` |
| `ERROR` | Failed operation, recovered | `warn` + analytics |
| `CRITICAL` | Data loss risk, exploit, server-wide break | `warn` + analytics + log in [[QA/Bug-Tracker]] when fixed |

- Throttle repeated identical logs (same `code` + `userId`) to 1 per 10 s.
- Client logs use the same format but never include other players' data.

## Related
- [[System/Security-Standards]] · [[System/DataStore-Protocol]] · [[Integrations/API-Standards]] · [[Testing/TDD-Standards]]

## LihFolk References
- [[Error Handling - pcall xpcall and Promise Patterns]]
- [[Error Handling and Retries]]
- [[Crash and Error Telemetry]]
