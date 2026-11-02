---
title: Root motion versus in-place animation on Roblox
tags: [research, animation, r6, root-motion, networking, combat]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Root motion versus in-place animation on Roblox

**Purpose:** decide, for each R6 combat move, who moves the character through the world (the animation or the physics/gameplay code), so lunges, dashes and knockbacks do not snap, slide or desync their hitboxes.

## Mechanism (Unreal as the professional reference)

Unreal's documentation defines two modes:

- **In-place:** the root bone stays put and the movement component moves the character. If the animation's own body drifts, the mesh separates from the collision capsule during the cycle and snaps back at the end.
- **Root motion:** the root bone's displacement is extracted and applied to the capsule, so collision and visuals travel together and loops can chain from the last position.

Unreal lets the developer choose root motion from all sources or from **montages only** (one-off actions such as attacks). It ignores the vertical component while walking or falling, so gravity still applies.

God of War's combat talk summary adds design guidance:

- large backward hit-reaction translation pushed enemies off-screen, so the team reduced translation while keeping the impact;
- falls were hand-animated rather than fully physics-driven;
- "suck to target" pulls Kratos toward targets in range ([warping note](22%20Motion%20warping%20and%20target%20alignment.md)).

## The Roblox situation

Roblox has no built-in root-motion extraction for Humanoid characters. The HRP is the physical root, owned by the Humanoid and network ownership. An animation that translates the RootJoint moves the **visible torso relative to the HRP**, but the HRP and hitboxes stay where physics put them. At the end of the clip the torso offset returns to zero: the "snap back" Unreal describes.

**Choose per move:**

| Move type | Who moves the world position | Animation's job |
|---|---|---|
| M1 jab or cross with a small step (<0.5 studs) | Animation only (RootJoint offset), returning to 0 by the end of recovery | The full body lean and step. The offset is small enough that hitbox mismatch is negligible |
| Lunging strike (0.5–3 studs) | Gameplay code moves the HRP (velocity or CFrame tween, server-validated) on a curve matching the animation's intended root path | Animate in place (body pose only), plus at most a ±0.3-stud RootJoint offset for lean |
| Dash / dash-strike | Gameplay (existing Q dash: 0.34 s clips; physics moves) | In-place pose; dust at real foot contacts |
| Knockback / launch | Server physics/impulse (approved values unchanged) | Reaction pose layered on top; the hand-animated fall pose sequence reads by state (airborne, land) |
| Grabs / throws | The attacker or the system owns the victim's root during the throw ([grab ledger](L5%20Pose%20ledger%20-%20grab%20and%20throw.md)) | Paired poses aligned to a shared anchor |
| Cinematics | The cinematic system owns both roots (`CinematicUntil`) | Full root animation is allowed because no gameplay collision runs |

**Matching curves:** when code moves the HRP for a lunge, use the *same timing* as the animation's intended travel: a slow start in anticipation, the fastest movement in late startup, a stop at contact plus 2 frames. A linear tween under an eased body pose makes the feet skate. Feet planted while the HRP glides means a slide. The fix is either to animate a run-step cycle that matches the speed, or to make the travel airborne (a hop lunge).

**Upper/lower body split:** Animations 323 already plays hit reactions upper-body-only when the victim is still moving. Strike animations can do the same: leave the leg joints unkeyed so locomotion keeps the legs ([layering note](30%20Layering%20priorities%20weights%20and%20fades.md)).

## Failure checklist

- [ ] A large RootJoint translation (>0.5 studs) in a gameplay move: the visual snaps back and hitboxes mismatch.
- [ ] HRP moved by code with a different curve from the animation (skating).
- [ ] Client-side HRP movement during attacks without server validation (security; see the networking and security notes in the vault).
- [ ] Knockback distance changed while "polishing animation" (approved values are untouchable).
- [ ] Root offsets left non-zero at the end of a clip (the next clip starts displaced).

## Sources and what was read

- [Unreal Engine, Root Motion](https://dev.epicgames.com/documentation/en-us/unreal-engine/root-motion-in-unreal-engine): read the in-place vs root-motion definitions, the montage-only mode and Z handling.
- [God of War Evolving Combat summary](https://videohighlight.com/v/hE5tWF-Ou2k): third-party summary on hit translation and suck-to-target.
- Vault: [Animations 323](../../SMASH%20Production/Animations%20323.md) (upper-body reactions while moving), [Q dash](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Q%20dash.md), [Separating body motion from travel distance](../../Development%20Studies/Animation%20and%20rigging/Separating%20body%20motion%20from%20travel%20distance.md).

## Evidence limits and next exercise

Roblox-specific behaviour (the HRP versus RootJoint offset snapping) follows from how Motor6D works; it was not tested here. **Exercise:** in an offline place, play a clip with a 1.5-stud RootJoint forward offset at contact returning to 0. Log the HRP and Torso world positions per frame and capture the snap. Then repeat with the HRP moved by code and the offset limited to 0.3.

Related: [Index](INDEX.md) · [Motion warping](22%20Motion%20warping%20and%20target%20alignment.md) · [Dash-strike ledger](L6%20Pose%20ledger%20-%20dash-strike.md) · [Knockback and knockdown](20%20Knockback%20knockdown%20and%20get-up.md) · [Layering](30%20Layering%20priorities%20weights%20and%20fades.md)
