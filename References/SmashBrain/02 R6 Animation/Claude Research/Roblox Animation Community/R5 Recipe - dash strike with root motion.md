---
title: "Recipe: dash strike with root motion"
tags: [research, animation, roblox, recipe, root-motion, dash, track-h, claude-campaign]
date: 2026-10-25
---

# Recipe: dash strike with root motion

**Purpose:** a Roblox recipe for a travelling strike that ends where the body is (no fade-back slide), with the HumanoidRootPart, hitbox and camera all following.

## Recipe (60 fps, 30 frames, 6 studs of travel)

| Frame | Body (clip, in place) | HRP (script) | Marker |
|---|---|---|---|
| 0 | Stance (= locomotion first pose) | 0 studs | — |
| 0-4 | Anticipation: torso pitch back 8°, rear hip loads | 0 (HRP still) | `Vfx` "DashDust,on" at 4 |
| 4-12 | Travel: torso pitch forward 20°, lead arm chambered | 0 → ≈5.76 studs, ease-out (fast start) | — |
| 12 | Contact | ≈5.76 → 6.0 by f14 | `Hit` "1" |
| 12-14 | Hold (Constant) | holds | — |
| 14-30 | Recover to stance | 6.0 (stopped) | `Vfx` off at 16 |

- **Clip is authored in place** (no torso translation). The script moves the HRP along the same curve, so nothing has to fade back ([root motion](33%20Root%20motion%20modules%20and%20HRP%20drift.md), option 1). Alternatively author the translation and use a root-motion correction module after testing it.
- HRP curve: distance d(t) with ease-out, e.g. d = 6 × (1 − (1 − t)²) over frames 4-14 (t = 0..1).
- Collision: cast ahead each frame; stop the curve at a wall and still play contact.
- Server: hit detection uses the moved HRP; client plays the presentation ([Track K](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md)).
- Priority Action2 if the legs are keyed (they are: the dash owns the legs), fade in 0.03 s.
- Ending pose matches stance ([C5](C5%20Critique%20pattern%20-%20snap%20back%20at%20the%20end.md)); momentum ends at zero unless a launch follows.

## Application to Smash Universe

Template for lunges and dashes; Spider-Man's X jump-spin Haymaker adds vertical travel and spin ([A23](../R6%20Combat%20Animation/23%20Spins%20keys%20per%20revolution%20and%20axis%20control.md)) and its own reference timing from the owner's clip.

## Failure checklist

- [ ] Clip translates the torso while the script also moves the HRP (double travel).
- [ ] HRP moves linearly while the body eases (visible desync).
- [ ] No wall check (clips through the arena).
- [ ] Hitbox uses the start position.
- [ ] Ending pose not stance.

## Sources and what was read

Assembled from notes 33, C5, 14, 16 and [L6 dash-strike ledger](../R6%20Combat%20Animation/L6%20Pose%20ledger%20-%20dash-strike.md); DevForum 3843087 and 507636.

## Evidence limits

Untested proposal; travel distances must come from the hero's design and owner-approved ranges.

## Next exercise

Build it in a disposable place and record HRP versus torso position each frame; the difference should stay under 0.1 stud.

Related: [Recipe catalog](R0%20R6%20animation%20recipes%20catalog.md) · [Track H index](INDEX.md) · [A15 root motion](../R6%20Combat%20Animation/15%20Root%20motion%20versus%20in-place%20on%20Roblox.md)
