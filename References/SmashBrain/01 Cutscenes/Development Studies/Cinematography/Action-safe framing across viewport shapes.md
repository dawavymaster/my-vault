---
title: "Action-safe framing across viewport shapes"
tags: [development, art, cinematography]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Action-safe framing across viewport shapes

Blender provides safe-area and center-cut composition guides. [Official composition tools](https://docs.blender.org/manual/en/4.1/render/cameras.html).

For SMASH, define an action-safe region based on the supported game viewport and the owner's letterbox presentation, rather than copying broadcast margins. Keep the critical face, contact and travel direction inside that region. Decorative energy can extend outside it, but the player should not need a wider screen to understand what happened.

Check the actual field-of-view behavior as aspect ratio changes. The same camera transform may reveal more horizontal space on one display while cropping a hand on another. A shot designed around two actors at opposite edges is particularly fragile. Consider a slightly deeper arrangement, adjusted target offset or alternate framing before shrinking both actors until the cinematic loses impact.

A failure is a close-up with excellent desktop composition but a missing striking hand on a narrower viewport. Another is white subtitles overlapping the only visible contact after letterbox bars are applied. For future validation, create a contact sheet of the same key moments at the intended viewport shapes, with safe guides and subtitle areas visible. Then watch motion at each shape because a pose can briefly escape the safe area between selected stills. Preserve Theme089/Inked Steel UI and the owner's subtitle direction; this note concerns cinematic framing, not permission to redesign interface art. Record any shot-specific alternate framing as part of the cinematic asset contract.

Related: [Discipline index](INDEX.md) · [Matching Blender lenses to Roblox field of view](Matching%20Blender%20lenses%20to%20Roblox%20field%20of%20view.md) · [Eyeline targets and headroom during moving close-ups](Eyeline%20targets%20and%20headroom%20during%20moving%20close-ups.md) · [Near-plane clipping in costume and weapon close-ups](Near-plane%20clipping%20in%20costume%20and%20weapon%20close-ups.md)

## Sources and evidence scope

- [Blender Manual 4.1 - Camera safe areas](https://docs.blender.org/manual/en/4.1/render/cameras.html)
