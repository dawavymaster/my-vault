---
title: "Missing-track keys and sporadic twitch"
tags: [research, animation, roblox, twitch, debugging, track-h, claude-campaign]
date: 2026-10-25
---

# Missing-track keys and sporadic twitch

**Purpose:** record a classic Roblox cause of "spazzing" limbs that only appears at runtime, and its modern equivalents, so twitch diagnosis checks track membership before touching easing.

## Mechanism (own words)

A 2017 DevForum tutorial (53495) describes body parts making sporadic movements in game while the editor preview looked perfect. The cause: at a red-marked keyframe, a part that had visibly moved was **not listed on the timeline** for that key. Scrubbing showed the editor's own interpolation; the exported data lacked the pose. The fix was to select the missing part at that key and nudge its rotation handle without changing it ("wiggle it", as a reply put it), which writes a real pose.

The general lesson: what the editor shows while scrubbing is not proof of what was saved. Three modern relatives of the same fault:

| Symptom | Likely cause | Check |
|---|---|---|
| Limb snaps once per loop | Joint keyed in some keyframes but absent in others; the runtime interpolates from a different neighbour | Per-joint key list for the whole clip |
| Limb drifts toward rest pose mid-move | Joint missing entirely from the clip, so lower-priority tracks drive it | Does the clip key every joint the move needs? |
| Keys vanish after optimisation | Native editor removes intermediate keys when 3+ consecutive keys are identical, and drops tracks holding only default values | Compare key counts before and after |

The last row is official behaviour (Animation Editor "Optimize keyframes"). It is harmless for holds but can delete a deliberate "hold at rest pose" track that protected a joint from a lower-priority animation.

## Application to Smash Universe

- An identity-pose track is not empty. If an M1 clip must freeze the off arm against locomotion, that joint needs real keys, and optimisation may strip them. After any optimisation, re-check per-joint track presence.
- Add "track membership" as step 1 of the [editor-versus-game triage](18%20Editor-versus-game%20mismatch%20triage.md), before easing and priority.
- Eclipse exports through its own module exporter. The same verification applies: list which joints have poses in the exported KeyframeSequence.

## Failure checklist

- [ ] Twitch blamed on easing before the per-joint key list was checked.
- [ ] Keyframe optimisation run without a before/after key count.
- [ ] A "hold" joint relied on having no keys.
- [ ] Editor scrub accepted as proof of saved data.

## Sources and what was read

- DevForum tutorial (lead): "How to Fix Odd Movements in Animations (Animation Editor)", https://devforum.roblox.com/t/53495. First post and replies read.
- Roblox Animation Editor, "Optimize keyframes": https://create.roblox.com/docs/animation/editor. Read.

## Evidence limits

The 2017 editor bug may no longer reproduce. The modern rows are inferences from documented behaviour.

## Next exercise

Write a read-only script that prints, for one KeyframeSequence, a table of joint name × keyframe time with a mark where a pose exists. Use it on one SMASH M1 clip.

Related: [Track H index](INDEX.md) · [Editor-versus-game triage](18%20Editor-versus-game%20mismatch%20triage.md) · [A29 fault tree](../R6%20Combat%20Animation/29%20Fault%20tree%20for%20stiff%20or%20twitchy%20R6%20combat.md) · [Per-joint priority](12%20Per-joint%20priority%20and%20the%20weight-sum%20rule.md)
