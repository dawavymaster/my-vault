---
title: "Recipe: hit reaction overlay on a moving victim"
tags: [research, animation, roblox, recipe, reaction, layering, track-h, claude-campaign]
date: 2026-10-25
---

# Recipe: hit reaction overlay on a moving victim

**Purpose:** an upper-body flinch that reads instantly on a victim who keeps running, using Roblox's per-joint priority rules.

## Clip contract

| Item | Value |
|---|---|
| Joints keyed | RootJoint (pitch/yaw), Neck, both shoulders |
| Not keyed | Hips |
| Priority | Action3 (above M1 strikes at Action2) |
| Play | `Play(0, 1, 1)` (no fade: the first frame must be exact) |
| Stop | natural end, fade-out 0.15 s |
| Length | 15 frames at 60 fps |

## Pose timeline (60 fps; hit from the front)

| Frame | Torso pitch | Neck pitch | Shoulders | Note |
|---|---|---|---|---|
| 0 | −10° (back) | −14° (head snaps back) | Both arms flung 15° outward | First-frame flinch, the biggest change |
| 3 | −12° | −16° | 18° | Peak (overshoot) |
| 8 | −6° | −7° | 8° | Recovery |
| 15 | ≈ 0 | ≈ 0 | ≈ guard | Matches stance overlay |

Direction variants: mirror for hits from left or right (torso yaw ±12°, neck yaw ±15°). Hit from behind: torso pitch forward.

## Sync

- Start on the hit confirmation, inside the same frame as the attacker's hitstop.
- Freeze this track during hitstop too, then resume.
- Standing (non-moving) victims may use a full-body version at Action4 with hips keyed for a small step back.

## Application to Smash Universe

M1 victims: this overlay plus short stun (owner-approved). X/C/V: heavier variants. Knockdown full-body reactions only for G.

## Failure checklist

- [ ] Fade-in on the reaction (late flinch).
- [ ] Hips keyed while the victim runs (legs freeze).
- [ ] Reaction priority below the victim's own attack (gets swallowed).
- [ ] Same reaction for every hit direction.
- [ ] Not frozen during hitstop.

## Sources and what was read

Assembled from notes 12, 14, 34, 35 and [A19 hit reaction tiers](../R6%20Combat%20Animation/19%20Hit%20reaction%20tiers%20and%20the%20first-frame%20flinch.md); community critique "reaction too quick to read" (B33) and death critiques (DevForum 1087970, 2541312).

## Evidence limits

Untested values.

## Next exercise

Play the overlay on a running dummy in a disposable place; confirm legs are unchanged and the flinch appears on the hit frame.

Related: [Recipe catalog](R0%20R6%20animation%20recipes%20catalog.md) · [Track H index](INDEX.md) · [L8 reaction ledger](../R6%20Combat%20Animation/L8%20Pose%20ledger%20-%20hit%20reaction%20and%20knockdown.md)
