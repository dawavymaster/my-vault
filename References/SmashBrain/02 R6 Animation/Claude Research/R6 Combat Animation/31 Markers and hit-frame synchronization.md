---
title: Markers and hit-frame synchronization
tags: [research, animation, r6, markers, events, networking]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Markers and hit-frame synchronization

**Purpose:** keep the visible contact pose, the server's hit time, the impact VFX and the sound on the same frame, using named animation events without letting the animation decide damage.

## Mechanism (sources)

- **Roblox animation events:**
  - enable "Show Animation Events" in the editor and add a named event with an optional parameter string at a frame;
  - at runtime, `AnimationTrack:GetMarkerReachedSignal(name)` fires with that parameter;
  - events can be copied and pasted across the timeline;
  - `KeyframeReached` is deprecated.
- **DevForum R6 critique:** a reviewer suggested timing markers so a script fires a muzzle flash exactly when the gun fires.
- **SMASH practice (Animations 323):** purchased pack strikes are **time-warped** so their measured impact frame lands on the server's existing contact second (`HeroCatalog084 m1.contacts`). Hit timing, damage and hitboxes are unchanged. This is the right direction of dependency: the animation adapts to the server, never the reverse.
- **Vault:** [Animation markers as semantic production cues](../../Development%20Studies/Animation%20and%20rigging/Animation%20markers%20as%20semantic%20production%20cues.md) and the 2026-10-17 combo note say markers are presentation coordination, not damage authority.

## R6 translation: a standard combat marker set

| Marker | Fires at | Drives (client presentation only) |
|---|---|---|
| `Telegraph` | Start of readable anticipation | Optional charge VFX at the origin; the opponent-side cue |
| `Release` | First frame of the fastest motion | Enable the limb Trail; whoosh sound |
| `Contact` | First frame of maximum reach (= server contact time) | Impact flipbook at the contact attachment *if* the server confirms a hit; otherwise whiff dust or nothing |
| `TrailOff` | Contact + 2–4 f | Disable the Trail |
| `FootPlant` (param `L` or `R`) | Each planned foot plant | Dust or footstep at that foot's bottom |
| `CancelOpen` | Start of the cancel window | (Debug overlay only; the server owns cancels) |
| `Recovered` | Pose ready (= server input unlock) | Nothing; used to verify sync in tests |

**Confirm-gated effects:** the client plays `Release` effects immediately for responsiveness. Contact effects wait for the server's `Hit`, `Block` or `Parry` FX event. If that event arrives late (network delay), show the impact at most about 100 ms late, or skip it. Never show a hit spark on a whiff. Hitstop starts on confirm too ([hitstop](05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md)).

**Retiming discipline:** after any retime ([retiming note](../../Development%20Studies/Animation%20and%20rigging/Retiming%20an%20action%20without%20moving%20its%20meaning.md)), move the markers with their poses and re-verify that `Contact` matches the server contact second within ±1 frame at 60 fps (±16.7 ms). Store the expected contact second as the marker parameter (e.g. `Contact` with "0.133") so a test can assert it.

## Failure checklist

- [ ] The marker's time differs from the server contact second by more than 1 frame.
- [ ] Damage or hitboxes triggered by a client marker (authority violation).
- [ ] A hit spark plays on whiffs.
- [ ] Markers left behind after a retime.
- [ ] `KeyframeReached` used in new code.
- [ ] Foot dust fires at a fixed time while the foot actually plants elsewhere.

## Sources and what was read

- [Roblox animation events](https://create.roblox.com/docs/animation/events): read the creation and detection flow and parameters.
- [Roblox AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack): read GetMarkerReachedSignal and the KeyframeReached deprecation.
- [DevForum feedback on animation](https://devforum.roblox.com/t/feedback-on-animation/1778632): read the marker suggestion.
- Vault: [Animations 323](../../SMASH%20Production/Animations%20323.md), [Remotes and events](../../../09%20Physics%20and%20Networking/SMASH%20Production/Remotes%20and%20events.md).

## Evidence limits and next exercise

Marker firing precision under frame drops was not documented on the fetched pages. **Exercise:** in an offline place, log `os.clock()` at `Contact` and at the server hit event for 50 M1s at 60 fps and at a throttled 30 fps. Report the distribution of offsets.

Related: [Index](INDEX.md) · [Startup active recovery](03%20Startup%20active%20recovery%20as%20a%20body%20contract.md) · [Layering](30%20Layering%20priorities%20weights%20and%20fades.md) · [Contact holds](07%20Contact%20holds%20and%20impact%20frames.md) · [Combo strings](25%20Combo%20strings%20and%20repetition%20control.md)
