---
title: "Recipe: paired grab playback"
tags: [research, animation, roblox, recipe, grab, paired, track-h, claude-campaign]
date: 2026-10-25
---

# Recipe: paired grab playback

**Purpose:** the runtime half of a two-character grab: alignment, synchronized start and release, within SMASH's X/C/V limits. Poses come from [L5](../R6%20Combat%20Animation/L5%20Pose%20ledger%20-%20grab%20and%20throw.md).

## Authoring

- Animate attacker and victim on one timeline with the victim's HRP at a fixed authored offset from the attacker's HRP (e.g. 3.0 studs in front, facing back). Record that offset in the brief.
- Two exports: `Grab_Attacker`, `Grab_Victim`, same length, same FPS (60).
- Markers on the attacker: `Grab` (contact frame), `Release` (launch frame), `Vfx`, `Sfx`.

## Runtime sequence (server-owned)

| Step | Action | Value |
|---|---|---|
| 1 | Validate range and state | Within grab range; victim not in a protected state |
| 2 | Align | Victim HRP = attacker HRP × offset; ground height checked |
| 3 | Lock | AutoRotate false on both; victim physics forces off; victim controls disabled for the hold |
| 4 | Play | Both tracks preloaded; `Play(0, 1, 1)` on both in the same server step; Action4 |
| 5 | Hold | ≤0.35 s from Grab to Release (owner cap; Spider-Man X carry ~0.6 s is the documented exception) |
| 6 | Release | On `Release`, restore victim physics, apply the authored launch (knockback) or stagger |
| 7 | Restore | AutoRotate true; both tracks end into stance or reaction |

## Application to Smash Universe

Use for all X/C/V grabs. Knockdown remains G-only; a grab ends in a launch or stagger.

## Failure checklist

- [ ] Victim offset differs from authored (hands miss).
- [ ] Tracks start in different steps.
- [ ] Hold exceeds 0.35 s without an approved exception.
- [ ] Victim keeps input during the hold.
- [ ] Release launch fights the victim's own physics state.

## Sources and what was read

Assembled from [32 Paired takedowns](32%20Paired%20takedown%20animations%20in%20practice.md) (DevForum 1625809, 3001411, 3178584, 3630207), [19 Loading](19%20Loading%20tracks%20once%20and%20the%20Animator%20contract.md), owner preferences.

## Evidence limits

Untested; network latency between viewers is not handled here.

## Next exercise

Two-client local test: measure hand-to-victim distance at the `Grab` marker on both clients.

Related: [Recipe catalog](R0%20R6%20animation%20recipes%20catalog.md) · [Track H index](INDEX.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
