---
title: Startup, active and recovery as a body contract
tags: [research, animation, r6, combat, frame-data, phases]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Startup, active and recovery as a body contract

**Purpose:** make every R6 attack's body motion say the same thing as its gameplay phases, so players can read threat, contact and vulnerability from the silhouette alone.

## Mechanism

Frame-data guides split an attack into three gameplay phases: startup, active and recovery. Animation adds a fourth idea on top: what the body is *doing* in each phase. When the two disagree, the move feels broken:

- the arm is still loading but the hit already landed (an invisible hit);
- the arm is fully extended but nothing happens (a whiff that looked like a hit);
- the pose looks ready while input is locked (sluggish controls).

The vault's concept note [Startup threat and recovery as promises](../../../14%20Studio%20Production/Knowledge/Concepts/Startup%20threat%20and%20recovery%20as%20promises.md) states the same idea from the design side.

Sonic Hurricane's explainer adds a mechanic: when a single-hit attack connects, the rest of its active window becomes recovery. So the contact pose should be the active pose's *first* frame, not its last. Fighting-game designers also tie cancels to these boundaries: the next move can interrupt recovery only inside a window.

## R6 translation: what each phase looks like on six blocks

| Phase | Body job | R6 expression | Typical share of a 22-frame M1 at 60 fps |
|---|---|---|---|
| Startup, early | Commit: show the intent | Torso yaw away 10–30°, weight shifts toward the rear foot (root lat/back 0.1–0.25), striking arm pitches back or in toward the body | f0–3 |
| Startup, late | Release: fastest change | Torso unwinds through neutral, arm accelerates; the largest per-frame rotation happens here | f4–7 |
| Active (contact) | Deliver: the clearest silhouette | Arm at full reach (pitch 85–95° for a straight), torso turned 15–30° past neutral, head on target, rear leg supporting; hold 2 frames | f7–9 |
| Recovery, early | Absorb: follow-through | The arm overshoots 5–10° then retracts, the torso continues 5° and settles, the root returns half its shift | f9–14 |
| Recovery, late | Re-arm: return to guard or the next anticipation | The guard re-forms, and the pose doubles as the next move's startup frame 0 | f15–21 |

**Key rule:** put the largest angular velocity in late startup, *before* contact, and decelerate after it. A strike that is still accelerating at contact reads as passing through the target. A strike that decelerates *before* contact reads as weak.

## Cancels and buffered strings

For chained M1s, late recovery of hit *n* is the startup of hit *n+1*. Author recovery frames 15–21 so they are a valid anticipation for the next hit. For example, after a left jab the right shoulder has already pulled back 10–15° as the left arm retracts. If the input never comes, a separate return-to-guard clip of 8–12 frames blends in. This avoids the "every punch starts from neutral" robotic look. (See [Combo strings](25%20Combo%20strings%20and%20repetition%20control.md).)

## Marker contract

Name the boundaries as animation events: `Startup`, `Release`, `Contact`, `RecoveryStart`, `CancelOpen`, `Ready`. Their times must equal the server's phase times, or be time-warped to them, as Animations 323 already does for purchased pack strikes. The marker never grants damage ([marker note](31%20Markers%20and%20hit-frame%20synchronization.md)).

## Failure checklist

- [ ] Contact frame is not the first frame of maximum reach.
- [ ] Peak angular speed happens after contact.
- [ ] Recovery pose looks ready while input is locked, or the reverse.
- [ ] Every chained hit restarts from the same neutral guard.
- [ ] A projectile move keeps a full arm "active" pose after the projectile has left. Guides note that projectile users have only startup and recovery in their own body.
- [ ] Marker times drift from server times after a retime.

## Sources and what was read

- [Dreamcancel frame data guide](https://dreamcancel.com/?p=2109): read the phase definitions and the projectile note.
- [Sonic Hurricane, impact freeze](https://sonichurricane.com/?p=1043): read that the remaining active frames convert to recovery on hit, and the cancel-window role.
- [Critpoints](https://critpoints.net/2023/02/20/frame-data-patterns-that-game-designers-should-know/): read the cancel/link definitions.
- Project timing: [Animations 323](../../SMASH%20Production/Animations%20323.md), which time-warps pack strikes to the server contact second.

## Evidence limits and next exercise

The phase shares are an original proposal from the published patterns, not measurements of shipped games. **Exercise:** take one existing SMASH M1. Log per-frame shoulder angular speed and find the peak frame. Compare it with the server contact frame. Report the offset in frames and whether the peak precedes contact.

Related: [Index](INDEX.md) · [Frame budgets](02%20Frame%20budgets%20and%20fighting-game%20frame%20data.md) · [Anticipation](04%20Anticipation%20inside%20a%20responsive%20move.md) · [Contact holds](07%20Contact%20holds%20and%20impact%20frames.md) · [Markers](31%20Markers%20and%20hit-frame%20synchronization.md)
