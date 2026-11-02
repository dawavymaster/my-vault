---
title: "Remote Registry"
created: "2026-11-03"
type: system
status: active
up: "[[Luau-Architecture-MOC]]"
related:
  - "[[System/Security-Standards]]"
  - "[[System/Luau-Architecture]]"
tags:
  - luau
  - networking
  - security
---

# Remote Registry

## TL;DR
- Source of truth is `src/shared/Remotes.luau` (`DEFINITIONS`). This note mirrors it with the **security** view: who validates what. Update both in the same commit.
- Every client→server remote is **intent-only**: args arrive as `unknown`, are type-checked, rate-limited and re-validated on the server ([[System/Security-Standards]]).
- Services create remotes in `Init()` (`Remotes.create*`); Controllers fetch them in `Start()` (`Remotes.waitFor*`, 10 s timeout).
- ⚠ The 5 `Crew*` remotes have **no server handler yet** (no CrewService). Nothing on the server listens, so they are inert, not unsafe.

## Remotes
| Remote | Kind | Direction | Owner | Payload | Server validation | Status |
|---|---|---|---|---|---|---|
| `RequestIslandTierUnlock` | Function | Client → Server | ProgressionService | `() -> UnlockResult` | No args trusted; 1 s per-player cooldown (`REQUEST_COOLDOWN`); cost and tier re-checked against server profile | live |
| `CrewSendInvite` | Event | Client → Server | CrewService | `(target: Player)` | Must: `typeof(target) == "Instance"` and `target:IsA("Player")`, not self, in same server; cooldown | **no handler** |
| `CrewInviteResponse` | Event | Client → Server | CrewService | `(inviterUserId: number, accepted: boolean)` | Must: integer userId with a pending invite to this player; boolean check | **no handler** |
| `CrewLeave` | Event | Client → Server | CrewService | `()` | Must: player is in a crew; cooldown | **no handler** |
| `CrewInviteReceived` | Event | Server → Client | CrewService | `(inviterUserId: number, inviterName: string)` | Client treats args as `unknown` (CrewController does) | **no sender** |
| `CrewStateChanged` | Event | Server → Client | CrewService | `(state: CrewState)` | Client sanitizes `raw: unknown` (CrewController does) | **no sender** |

## Adding a Remote
1. Add the row to `DEFINITIONS` in `src/shared/Remotes.luau` and to the `RemoteName` type.
2. Add the row here, with its server-validation column filled in **before** writing the handler.
3. Create it in the owning Service's `Init()`; handle args as `unknown` per [[System/Security-Standards]].
4. Add a spec case to `tests/shared/Remotes.spec.luau`, then run [[Workflows/Validation-Loop]].

## Related
- [[Luau-Architecture-MOC]] · [[System/Firewall-Security]] · [[GDD/Core-Loop/Crew-Formation-and-Matchmaking]]
