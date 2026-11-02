---
title: "Visual regression with matched conditions"
tags: [development, quality-assurance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Visual regression with matched conditions

Related: [Discipline index](INDEX.md) · [Regression boundaries for approved behavior](Regression%20boundaries%20for%20approved%20behavior.md) · [Evidence labels and test completion](Evidence%20labels%20and%20test%20completion.md) · [Evidence levels for reference studies](../../../14%20Studio%20Production/Knowledge/Concepts/Evidence%20levels%20for%20reference%20studies.md)

Visual comparison is only persuasive when the images describe the same conditions. Record camera pose, field of view, viewport, graphics setting, lighting state, action time and the referenced asset revision. A prettier screenshot taken from a different angle can conceal a regression in silhouette, contact or UI layout.

Roblox's hardware guidance distinguishes real device behavior from emulator checks. [Test on hardware](https://create.roblox.com/docs/performance-optimization/test-on-hardware) Use fixed captures for layout and composition, then verify readability on the relevant device. For animation or VFX, pair matched frames with normal-speed playback; a single strong pose cannot establish timing, continuity or cancellation behavior.

In SMASH, keep approved UI and locomotion examples as protected baselines. Define the intended change before comparing, such as clearer weapon contact or less screen obstruction. Inspect both that target and nearby features that could regress. Avoid demanding pixel identity where engine lighting or nondeterministic particles create harmless variation; instead define the meaningful invariant, like an unobscured target silhouette. Record any manual judgment and its rationale. If only sampled frames were inspected, say so explicitly. The evidence should support a specific conclusion and preserve uncertainty rather than presenting a polished image as proof of complete in-game quality.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
