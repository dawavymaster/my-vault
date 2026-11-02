---
title: "Default Animate script internals"
tags: [research, animation, roblox, animate-script, locomotion, track-h, claude-campaign]
date: 2026-10-25
---

# Default Animate script internals

**Purpose:** document what the Roblox default `Animate` script does (from docs and community-quoted code), because many "my animation glitches" reports are really Animate-script behaviour.

## Mechanism (own words)

Official (Use animations page):
- Default character animations (run, walk, jump, idle ×2, fall, swim, swim idle, climb) live as Animation objects under the character's `Animate` script: e.g. `Animate.run.RunAnim`, `Animate.idle.Animation1`.
- To replace them: a server Script connects `CharacterAppearanceLoaded`, stops all playing tracks with `Stop(0)`, then sets each `AnimationId`.
- Idle variants are picked at random by `Weight` values (chance = weight / total).
- Default and catalog animations play at **Core** priority.
- When replacing a default animation, rename its final key `End`.

Community-quoted code and findings:
- R6 `onRunning(speed)` (2226262): `speed > 0.01` → play walk with 0.1 s fade, scale speed only for the default walk id, else play idle. The poster fixed a landing glitch (stopping movement at the moment of landing) by testing `Humanoid.MoveDirection.Magnitude > 0` instead of the Running speed.
- Replacing IDs from a LocalScript only changes them for that client (1346686).
- "Remove the idle look-around" (1081776, title only) is a frequent request: the second idle variant.
- Several community replacements exist (SimpleAnimate 3366018, Animate 2 2543851, AnimateController 4282580, a 2026 "remade Animate"). They are leads, not recommendations.
- A 2020 staff note said the default Animate script had not yet moved to `WaitForChild("Animator")`; current versions may differ.

## Application to Smash Universe

- SMASH locomotion is BZ1 Movement Pack 322. First establish (read-only) whether SMASH still runs a default-derived Animate script or its own controller. Every rule here only applies in the first case.
- Any custom clip that must override locomotion needs priority above Core; the stock animations are at Core.
- If heroes use custom walk ids through an Animate copy, verify speed scaling ([run note](25%20R6%20run%20cycle%20lean%20and%20speed%20scaling.md)).

## Failure checklist

- [ ] IDs replaced from a LocalScript.
- [ ] Replacement done on CharacterAdded before appearance loaded (defaults restored afterwards).
- [ ] Combat clip published at Core.
- [ ] Assumed the stock script speed-scales custom walks.
- [ ] Final key not renamed `End` for a default replacement.

## Sources and what was read

- Roblox Use animations: https://create.roblox.com/docs/animation/using. Read in full.
- Roblox Animation Editor (End keyframe): https://create.roblox.com/docs/animation/editor. Read.
- DevForum (leads): 2226262, 1346686 (https://devforum.roblox.com/t/ID). Read. 1081776, 3366018, 2543851, 4282580 seen in listings; 3366018 and 2543851 first posts fetched.
- Roblox staff announcement: https://devforum.roblox.com/t/857129. Read.

## Evidence limits

The current Animate source was not opened; community quotes date from 2023.

## Next exercise

Read-only: in a SMASH test place, list the scripts named `Animate` on a spawned character and whether each was replaced.

Related: [Track H index](INDEX.md) · [Run cycle](25%20R6%20run%20cycle%20lean%20and%20speed%20scaling.md) · [Per-joint priority](12%20Per-joint%20priority%20and%20the%20weight-sum%20rule.md) · [Jump and landing](27%20Jump%20fall%20and%20landing%20timing.md)
