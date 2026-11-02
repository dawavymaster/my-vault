> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: system
game: ufo-for-eggs
tags: [game/ufo-for-eggs, system, reference]
updated: 2026-10-21
status: active
sources:
  - UfoSim.luau (S.RUN, S.timeout, S.expiredReason)
  - UfoRunServer.luau + children UfoRunPhases / UfoRunCarry / UfoRunPodium / UfoRunTests
  - UfoGuardianServer.luau, UfoRun.luau, UfoEscape.luau (client)
  - UfoConfig.luau (C.RUN, C.TIMING, C.LAUNCH, C.FLIGHT, C.GUARDIANS, C.EMERGE)
  - CONTRACT.md "Run state machine", skill references/architecture.md
---
# UFO Run State Machine

#game/ufo-for-eggs #system

> [!info] One rule
> **The server decides every outcome**: timing band, landing spot, egg roll, escape validity, success or failure. `F.transition(p, to, reason)` is the **only** writer of `run.state`, and it asserts `S.canTransition` first. The client only renders the Fx "Run" data and sends `Board`, `StopTiming`, `Resync` and the unreliable `EscapeState` buffer (UfoRunServer.luau header L1-9).
> Back to [[UFO for Eggs Hub]] · Related: [[UFO Economy and Odds]] · [[Receipts and Security Model]] · [[Swoozy Glossary]]

One run per player, held **in server memory only** (never saved). Code is split across `UfoRunServer.luau` (helpers, `F.transition`, RunCast, end states, Acts) and child modules `Run.Phases` (board to escape packets, guardian outcomes), `Run.Carry` (carried egg, UFO template, parked UFO), `Run.Podium` and `Run.Tests` (split in e7c8bd6, zero behaviour change).

## State diagram

The legal moves are the table `S.RUN` in `UfoSim.luau` L14-19.

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Training
    Idle --> Boarding : Act Board
    Training --> Idle
    Training --> Boarding
    Boarding --> Timing : board anim done
    Boarding --> Aborted : timeout 5 s or died
    Timing --> Launching : StopTiming or meter ran out
    Timing --> Aborted : timeout 8 s or died
    Launching --> Extracting : flight duration done
    Launching --> Aborted : duration plus 3 s
    Extracting --> Escaping : emerge shot done
    Extracting --> Aborted
    Extracting --> Failed : died
    Escaping --> Succeeded : crossed Safe Gate
    Escaping --> Failed : Caught, Died, Invalid
    Escaping --> Aborted
    Succeeded --> Delivering
    Delivering --> Idle : hold then finish
    Failed --> Idle : END_HOLD 1.5 s
    Aborted --> Idle
```

> [!note] Training is a legacy state
> `Training` is still in `S.RUN` and the client and server still treat it like Idle, but the trainer stations and the `TrainStart` act were removed on 2026-10-18 (8d9ae2e, UfoServer.luau L1674 comment). Nothing should enter it any more - **UNVERIFIED** (no full code audit of every path).

## Timeouts

From `C.RUN.TIMEOUTS = {Boarding = 5, Timing = 8, LaunchingExtra = 3, Extracting = 8, Escaping = 180}` (UfoConfig.luau ~L866) and `S.timeout` (UfoSim.luau L24-31). A watchdog runs every `C.RUN.WATCHDOG = 5` s.

| State | Timeout | What happens on expiry |
|---|---|---|
| Boarding | 5 s | Aborted "Timeout" |
| Timing | 8 s | Aborted "Timeout" (a missed tap after `startAt + MaxDuration + 0.5` counts as WEAK first) |
| Launching | launch duration + 3 s | Aborted "Timeout" |
| Extracting | 8 s | Aborted "Timeout" |
| Escaping | 180 s | ends as **Caught** (`S.expiredReason`, P1 fix 8c26dd5): back to your pen, no egg |

## What each state does

| State | Server | Client | Remotes / Fx |
|---|---|---|---|
| **Idle** | Run record absent (`F.runState` returns "Idle"). Your UFO is parked on your pad (`Runtime.ParkedUFOs`, Run.Carry). | HUD normal; LAUNCH button near your pad. | - |
| **Boarding** | `Board` checks: Idle, within `PAD_MAX_DISTANCE = 12` of own pad, `LAUNCH_COOLDOWN = 1.0` s since the last run, pending eggs below `PENDING_EGG_CAP = 10`, profile loaded. Locks the character (WalkSpeed 0, JumpHeight 0), clones the UFO tier model, seats the avatar. Board time `BOARDING = 0.8` s (first 3 launches 1.2 s, Quick Boarding 0.4 s). | Board animation. | Act `Board` (cooldown 1.0). Fx `Run` Boarding {runId, lane, tier, quick}. RunCast to others. |
| **Timing** | Sends a session id + start time; accepts **one** `StopTiming` whose id matches (marked `submitted` before any yield; taps under 0.15 s are ignored). Band from `C.TIMING`. | Meter: tap on the green. | Act `StopTiming(sessionId)` (cooldown 0.1). Fx `Run` Timing {sessionId, startAt, period, bands, maxDuration}. |
| **Launching** | Computes landing = `M.landing` (snapped down to built landing sites, never past MaxRange; scatter after the first 3 launches). Character anchored + attribute `InUfo`. Waits `duration`. | Owner's client flies the replica from Fx data; others see it via RunCast / Ghosts. | Fx `Run` Launching {band, mult, landingDist, duration, laneX, zone}. |
| **Extracting** | Egg rolled at Launching start (`S.rollEgg` with server `F.rng`, luck, events, Lucky Zone). Guardian record created by `F.guardianEmerge` in phase "Emerge" - **never stepped, never catches**, and the UFO cannot move. | Beam + crack, egg rises while its size counts up, hold, then a fixed **guardian shot** (`C.EMERGE.SHOT = 1.8` s) and a hard cut to the chase camera. | Fx `Run` Extracting {startAt, duration, egg}. |
| **Escaping** | `F.guardianStart` turns the record into a chase. Positions come **only** from `EscapeState` packets checked by `S.checkEscape` (speed budget, corridor, altitude, dt). Success needs the Safe Gate crossed **and** a minimum time `returnDist / (vmax x ESCAPE_MIN_SPEED_MULT 1.25)`. | Hold W / Hold GO / Hold A to fly home, A/D or stick to steer (8485002). Threat HUD at 130 / 60 studs. | Unreliable `EscapeState` client to server (only in Escaping, max 20 per s, wrong size dropped, never banned). Unreliable `Snap` guardian to owner about 15 Hz. |
| **Succeeded** | `R.succeed` sets `rewardClaimed = true` **first**, then `F.addPendingEgg` (idempotent by runId), stats, quests, event tokens, analytics. Golden guardian escape = one better re-roll. | EGG SECURED. The avatar **stays seated** in the UFO through the gate (CABIN, 09893e8). | Fx `Run` Succeeded {egg, home}. |
| **Delivering** | Throttled save (`SAVE_THROTTLE = 6`). After `CABIN_HOME` the avatar leaves the cabin (`R.homeNow`), then the run finishes after `DELIVER_IDLE` (first egg 1 s). | UFO glides to the pen door (first egg) or your pad; arms-up carry (UfoCarryArms). | Fx `Run` Delivering {eggId}. |
| **Failed** | Reason Caught, Timeout, Invalid or Died. Holds `END_HOLD = 1.5` s, then Idle. Caught lands you `PEN_STEP = 6` studs in front of your pen. | "Caught!" text; every run sound loop stops and chase music fades to hub music (19711e8, c8e2885). | Fx `Run` Failed {reason}. |
| **Aborted** | Any early end (death in Boarding/Timing, timeout, leave). | Cleanup. | Fx `Run` Aborted {reason}. |

Every terminal state runs `janitor:clean()` and restores the character (CONTRACT.md). A `Resync` act (cooldown 2.0 s) re-sends the current run to a confused client.

## Timing bands

From `C.TIMING` (UfoConfig.luau L498-504). The first `ASSIST_LAUNCHES = 3` launches use ASSIST, which has **no WEAK band** (cf6ff46: the first 3 launches never fly at 0.5x).

| Band | STANDARD range | ASSIST range | Distance mult |
|---|---|---|---|
| WEAK | 0 - 0.35 | (none) | 0.5 |
| GOOD | 0.35 - 0.70 | 0 - 0.40 | 0.75 |
| GREAT | 0.70 - 0.90 | 0.40 - 0.75 | 0.9 |
| PERFECT | 0.90 - 1.0 | 0.75 - 1.0 | 1.0 |

STANDARD period 1.6 s, ASSIST 2.4 s, max duration 6 s.

## Guardian chase

> [!example] The "TAE tsunami" ruling
> Owner, 2026-10-18: guardians must "act exactly like the Throw an Egg tsunami". So **Flight Speed alone decides** the chase: the guardian waits `Grace` seconds at rest, accelerates like the UFO to its `Pursuit` speed and holds it. Lunges are off (`C.GUARDIAN_LUNGE = false`). Each zone's Pursuit sits between a fresh player's speed (caught) and the zone's recommended Flight Speed (escapes) - checked by the Lune `guardian_sim` / `zone_guardian_sim` suites (TUNING 7.41, DECISIONS).

- **One loop:** all escaping players' guardians are stepped in one 15 Hz loop with `UfoSim.guardianStep`. The player position is only the server's accepted escape sample, never a client claim (UfoGuardianServer.luau L1-9).
- **Catch rule (2026-10-19, TUNING 7.42):** no hold ring and no earliest-catch time. The guardian catches **the tick its swept mouth point** is within `CatchRadius = 10` of the UFO, **or its model box** touches the UFO sphere (`UfoRadius = 8.5`). Spawn is never closer than `Box.L / 2 + CatchRadius + SPAWN_MARGIN 20` behind the UFO (`C.EMERGE`), so it can't overlap at the start (ae17387, 2821882).
- **Outcomes** go to Run via `F.runEvent(p, "Shield" | "Caught" | "GaveUp")`; Run owns the result.
- **Shield:** only Farm has `Shield = 1`, and since 15ab343 it is only used on the tutorial's first run (that run's shield never runs out, 44b8d2d).
- **Moods** (`C.GUARDIAN_MOODS`, one per run): Sleepy 25 %, Grumpy 55 %, Hyper 20 %. They change only Grace / Telegraph / Cooldown now (Pursuit mult 1.00 for all). A **Golden Guardian** (2 %, pity 75 runs) gives a better egg if you escape it. Paying never touches guardians.
- **Lane walls:** guardians are clamped inside the lane using each mesh's measured `Span` (998bf36).

### Guardians per zone

| Zone | Guardian | Pursuit (studs/s) | Grace (s) | Start gap |
|---|---|---|---|---|
| Pip Pasture (Farm) | Cluckzilla (rooster) | 142 | 0.2 | 220 |
| Mossy Hollow | Grumblehoot (owl) | 122 | 0.45 | 200 |
| Sunny Dunes | Sandswoop (vulture) | 214 | 0.45 | 190 |
| Frosty Peaks | Blizzbeak (puffin) | 290 | 0.45 | 180 |
| Stomp Valley | Screechasaurus (pterodactyl) | 410 | 0.45 | 170 |
| Splashy Lagoon | Splashneck (swan) | 520 | 0.45 | 165 |
| Tumble Jungle | Tigerfly | 605 | 0.45 | 160 |
| Sugarpop Land | Lollibat | 715 | 0.45 | 160 |
| Zorb Moon | Zorblax (alien) | 850 | 0.45 | 160 |

Source: `C.GUARDIANS` (UfoConfig.luau L559-618).

> [!warning] Honkzilla is history
> The original slice guardian was **Honkzilla** (goose, Farm). It was replaced by the alien **Zorblax** on 2026-10-17 (1a59841), then Zorblax moved to zone 9 and Farm got **Cluckzilla** the rooster on 2026-10-19 (2679238, 32d7263). Older notes and the skill still say Honkzilla. The UfoAssets fallback chain is `Guardian_<Name>_Mesh -> Zorblax -> Honkzilla` (9320cc7).

## Anti-cheat inside a run

- Speed or teleport violations in `EscapeState` fail the **run** as "Invalid" and are logged; they **never ban** (CONTRACT.md, owner rule: lag and client bugs cause those).
- Packet checks (`C.FLIGHT.VALIDATION`): speed tolerance 1.12, max 20 packets, 6 s no-packet timeout, corridor limit 78 studs, violation fail score 12.
- More in [[Receipts and Security Model]].

## Tests

- Lune (`local\check.ps1`): suites `timing_sim`, `guardian_sim` (fresh FS 0 is caught, recommended speed escapes 95 %+), `zone_guardian_sim`, `extract`.
- Studio: `ServerStorage.UfoTest:Invoke("selftest")` includes `F.selftests.Run` / `Guardian` (whole selftest PASS 651, 2026-10-20).
- Harness verbs (Studio only): `band PERFECT|WEAK`, `skip`, `escape`, `run`, `chase:<zone>`, `reachzone:<Zone>`; client VisCmd `board`, `escape:<seconds>`.

## See also
TUNING (7.2 timing, 7.4 launch, 7.5 flight, 7.6 / 7.41 / 7.42 guardians) · Throw-an-Egg-Chase-Moments · MASTER_DIGEST · [[Bug and Fix Encyclopedia]] · [[Owner Rulings Index]]
