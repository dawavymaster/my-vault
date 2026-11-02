---
title: Layering, priorities, weights and fades on Roblox
tags: [research, animation, r6, roblox, layering, blending]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Layering, priorities, weights and fades on Roblox

**Purpose:** explain how Roblox combines several AnimationTracks on one R6 character, so combat clips can sit on top of locomotion (punch while running, guard while walking) without fighting it.

## Mechanism (Roblox documentation)

- **Priority** (`Enum.AnimationPriority`). The Animation Editor page lists precedence from highest to lowest: Action4, Action3, Action2, Action, Movement, Idle, Core. (The enum's numeric values are Idle 0, Movement 1, Action 2–5 and Core 1000, but Core is the *lowest* precedence per the editor page.) A higher-priority track overrides lower ones **on the joints it keys**.
- **Play(fadeTime, weight, speed):** defaults are 0.1 s fade, weight 1 and speed 1. `Stop(fadeTime)` also defaults to a 0.1 s fade. `AdjustWeight(weight, fadeTime)` blends weight over time. `AdjustSpeed(0)` freezes a track (used for hitstop).
- `Ended` fires after the fade-out completes. `Stopped` is marked deprecated, and so is `KeyframeReached`; use `GetMarkerReachedSignal` instead.
- The Animator overwrites each animated Motor6D's Transform between PreAnimation and PreSimulation every frame (Motor6D reference).
- Looping does not interpolate from the last key back to the first; duplicate the first keys at the end (editor page).

**Joint-level layering.** Common Roblox practice is that a track only affects the joints it has keyframes for. An upper-body "action" clip with no leg keys lets a lower-priority locomotion track keep driving the legs. A DevForum reply recommends making one animation a movement class and the other an action class to punch while running (search snippet). Verify this per-joint behaviour with a witness. SMASH's own pose pipeline (CityDirectionalAnimation, Anim323) already plays hit reactions upper-body-only on moving victims, so the project may layer in code rather than through Roblox priorities.

## R6 translation: layer plan for SMASH combat

| Layer | Priority (if using AnimationTracks) | Keys which R6 joints | Fade in / out |
|---|---|---|---|
| Locomotion (BZ1 pack 322) | Movement | All | as approved |
| Combat stance / guard hold | Action | RootJoint (torso lean), shoulders, neck. **Not the hips** while moving | 0.08 / 0.1 |
| M1 strikes while moving | Action2 | Shoulders, neck, RootJoint yaw ≤20° | **0.03–0.05 in** (snappy), 0.1 out |
| M1 strikes standing | Action2 | All, including hips for weight shift | 0.03 / 0.1 |
| Hit reaction (moving victim) | Action3 | Torso, neck, shoulders | 0 in (the first-frame flinch must be instant), 0.15 out |
| Hit reaction (standing) / knockdown | Action4 | All | 0 / 0.15 |
| Cinematic | handled by the cinematic owner | All | — |

**Fade time matters for snap:**

- The default 0.1 s fade means a strike's first 6 frames are a blend between guard and the strike's early pose. That softens the anticipation and can create the "odd in-between pose" twitch.
- For strikes, fade in at 0.03–0.05 s (2–3 frames) and author the first key close to the guard pose, so a short fade is invisible.
- For reactions, fade 0. The first flinch frame must be exact ([hit reactions](19%20Hit%20reaction%20tiers%20and%20the%20first-frame%20flinch.md)).

**Weight:** use weight below 1 only for *additive-feeling* overlays (a breathing guard at 0.3–0.5). Two full-weight tracks at the same priority keying the same joints blend unpredictably for an animator's intent. Avoid it.

## Failure checklist

- [ ] An action clip keys the legs while the character runs (legs freeze or fight).
- [ ] Default 0.1 s fade into a snappy strike (soft anticipation, in-between pose).
- [ ] A reaction fades in (the flinch arrives late).
- [ ] Two same-priority tracks keying the same joints at weight 1.
- [ ] Scripts writing Transform on joints a track keys (two writers).
- [ ] The loop's last frame is not a copy of the first.
- [ ] `KeyframeReached` used for new code (deprecated).

## Sources and what was read

- [Roblox AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack): read the method defaults, AdjustWeight/Speed, Ended and the deprecations.
- [Roblox AnimationPriority](https://create.roblox.com/docs/reference/engine/enums/AnimationPriority): read the enum values.
- [Roblox Animation Editor](https://create.roblox.com/docs/animation/editor): read the precedence order and the loop note.
- [Roblox Motor6D](https://create.roblox.com/docs/reference/engine/classes/Motor6D.md): read the Animator overwrite timing.
- [DevForum two R6 animations thread](https://devforum.roblox.com/t/how-do-i-play-two-r6-animations-at-once-without-interfering-with-eachother/4035178): search snippet only.
- Vault: [Animations 323](../../SMASH%20Production/Animations%20323.md), [Blend windows that preserve contact poses](../../Development%20Studies/Animation%20and%20rigging/Blend%20windows%20that%20preserve%20contact%20poses.md).

## Evidence limits and next exercise

Per-joint override behaviour and same-priority weight blending are not described on the fetched pages; they are community practice to verify. **Exercise:** on an offline R6, play a Movement walk plus an Action clip that keys only the right shoulder. Confirm the legs keep walking and only the right arm changes. Then add the same clip at Movement priority and record the blend.

Related: [Index](INDEX.md) · [Fault tree](29%20Fault%20tree%20for%20stiff%20or%20twitchy%20R6%20combat.md) · [Root motion](15%20Root%20motion%20versus%20in-place%20on%20Roblox.md) · [Markers](31%20Markers%20and%20hit-frame%20synchronization.md) · [Hit reactions](19%20Hit%20reaction%20tiers%20and%20the%20first-frame%20flinch.md)
