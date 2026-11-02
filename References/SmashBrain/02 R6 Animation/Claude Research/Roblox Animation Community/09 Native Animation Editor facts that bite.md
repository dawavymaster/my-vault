---
title: "Native Animation Editor facts that bite"
tags: [research, animation, roblox, animation-editor, track-h, claude-campaign]
date: 2026-10-25
---

# Native Animation Editor facts that bite

**Purpose:** collect the official Animation Editor behaviours that community threads keep tripping over, so the native editor can serve as a neutral witness for Eclipse exports.

## Mechanism (official facts, own words)

| Fact | Detail | Community trip-up |
|---|---|---|
| Default rate | 30 fps; timeline shows seconds:frames, so 0:15 is half a second | Blender users at 30 fps feel Studio playback is "slower" (3193170) |
| Default length | Timeline shows 1:00; type a longer value in the position box | "Not enough space to finish my flip" (880352), answered by typing a longer time |
| Key insertion | Right-click → Add Keyframe Here inserts at the time nearest the click, not at the scrubber | Keys land a frame off |
| Rotate/Move | R toggles; uses Studio snap increments | Set a rotation increment so a nudge doesn't change the pose |
| Looping | A looped clip does not interpolate from the last key back to the first; copy the first keys to the end | Loop "pops" |
| Priority | Seven levels set in the ⋯ menu; saved into the asset | Clips left at Core lose to everything |
| Save vs publish | Save writes a KeyframeSequence to ServerStorage (not replicated); publish creates the asset ID | Game references unpublished data |
| Default replacement | Rename the final key `End` (case-sensitive) when replacing default run/jump | Default animations misbehave at the end |
| Events | Event track is hidden until "Show Animation Events" | "How do I add markers?" (476330 reply) |
| Optimise | Removes middle keys of 3+ identical ones; drops default-only tracks | Hold tracks disappear ([08](08%20Missing-track%20keys%20and%20sporadic%20twitch.md)) |
| Custom rigs | AssemblyRootPart must be the part meant to stay still; PrimaryPart does not set it | "Torso moves the entire model" (467401) |

## Application to Smash Universe

- Use the native editor (or the 2026 Clip Editor) only as a **playback witness** for an Eclipse export, per [C18](../../../13%20Tools%20and%20Plugins/Claude%20Research/Tools%20Plugins%20Integrations/18%20Roblox%20native%20animation%20stack%202025-2026%20-%20Clip%20Editor%20Curve%20Editor%20Graphs.md). Do not author SMASH clips here.
- Never open an original in the Curve Editor; see [Curve Editor conversion](10%20Curve%20Editor%20conversion%20and%20Euler%20order.md).
- When comparing timings with an Eclipse project, convert using the clip's own FPS, not the editor's 30 fps default.

## Failure checklist

- [ ] Frame counts compared between tools without converting FPS.
- [ ] Loop exported without a duplicated first key at the end.
- [ ] Priority left at Core on a gameplay clip.
- [ ] Clip referenced from ServerStorage on the client.
- [ ] Custom rig whose assembly root is not the HumanoidRootPart.

## Sources and what was read

- Roblox Animation Editor: https://create.roblox.com/docs/animation/editor. Read in full.
- Roblox Animation events: https://create.roblox.com/docs/animation/events. Read in full.
- DevForum (leads): 880352 flips (https://devforum.roblox.com/t/880352), 3193170 FPS question (https://devforum.roblox.com/t/3193170), 467401 torso moving the model (https://devforum.roblox.com/t/467401). Read.

## Evidence limits

UI wording may differ in the 2026 Clip Editor; facts are from the docs page as fetched on 2026-10-25.

## Next exercise

Import one Eclipse export into a disposable place and walk this table, recording which facts held.

Related: [Track H index](INDEX.md) · [Curve Editor conversion](10%20Curve%20Editor%20conversion%20and%20Euler%20order.md) · [Seamless loops](22%20Seamless%20loops%20and%20DidLoop.md) · [Editor-versus-game triage](18%20Editor-versus-game%20mismatch%20triage.md)
