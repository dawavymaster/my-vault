---
title: K39 Cancel windows and action priority
tags: [research, combat, cancels, data, design]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K39 Cancel windows and action priority

**Purpose:** a data table of which action may interrupt which, and when, so cancels are deliberate design rather than side effects of missing busy checks.

## Mechanism

A **cancel** skips part of a move (usually recovery) to start another immediately; most commonly a normal attack is cancelled into a special on hit. Related ideas: a **link** waits for full recovery before the next move; a **gatling/chain** cancels normals into normals in a set order; a **kara cancel** cancels so early the first move barely shows, usually to borrow its movement. Games restrict cancels to windows and often require the first move to connect (hit-confirm), which rewards reading the outcome.

As data, each move lists:
- `cancelInto`: which actions may start during this move;
- `cancelFrom` / `cancelTo` times (relative to move start);
- `onHitOnly`: whether the cancel needs a confirmed hit or block.

The admission check becomes: if the current move's window is open and the new action is listed, end the current move (close its hit windows) and start the new one.

## Proposed defaults for Smash Universe

| From | Into | Window | Condition |
|---|---|---|---|
| M1 n | M1 n+1 | recovery | String continuation (0.37 s spacing in export) |
| M1 (any) | Q dash | recovery | Always (defensive escape) |
| M1 (any) | X/C/V | after contact time | On hit only (hit-confirm into ability) |
| X/C/V | Q dash | after active | Hero-specific, off by default |
| Any move | Block | none | Block only from Idle (avoid instant block-cancel abuse) |
| Any | G | none during HitStun | G cannot be started while stunned unless it is a designed reversal |

The export rule "an M1 never cancels an ability that was already activated; the caster keeps casting and simply cannot start another ability until the M1 stun ends" is a **hit-through** rule (the ability has armor against M1 interruption) and belongs in this table as `casting -> armor vs M1`.

## Application

Store the table in move data ([K57](K57%20Data-driven%20move%20definitions.md)). Training AI reads the same table to decide combos, and the lint script checks no X/C/V cancel creates a knockdown chain ([K58](K58%20Move%20data%20lint%20against%20owner%20rules.md)).

## Failure checklist
- Cancels that happen because a kit forgot to set `BusyUntil`.
- Cancel that leaves the first move's hitbox open.
- Block-cancel from attack recovery, making attacks risk-free.
- Undocumented hit-through behavior.

## Sources
- [Infil glossary](https://glossary.infil.net/): Cancel, Link, Gatling, Kara Cancel, Hit Confirm, Target Combo (read).
- Local export `Combat.Hit` comment for build 138 (M1 versus casting).

## Evidence limits
Defaults are proposals to review with the owner.

## Next exercise
Fill the table for one hero (Spider-Man) from live code and mark every cancel that exists by accident.

Related: [K Combat Systems Engineering](INDEX.md) · [K35 Combat state machine reference](K35%20Combat%20state%20machine%20reference.md) · [K40 Invincibility and armor on the server](K40%20Invincibility%20and%20armor%20on%20the%20server.md) · [Recovery windows that remain actionable](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Recovery%20windows%20that%20remain%20actionable.md)
