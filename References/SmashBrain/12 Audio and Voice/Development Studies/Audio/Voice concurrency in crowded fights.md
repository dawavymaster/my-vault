---
title: "Voice concurrency in crowded fights"
tags: [development, audio]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Voice concurrency in crowded fights

Related: [Discipline index](INDEX.md) · [Ducking with explicit ownership](Ducking%20with%20explicit%20ownership.md) · [Audio permissions and fallback assets](Audio%20permissions%20and%20fallback%20assets.md) · [Hero voice lines](../../SMASH%20Production/Hero%20voice%20lines.md)

Character identity benefits from voice, but a crowded roster can create an unintelligible wall of dialogue. Categorize lines by function: an important personal instruction, a recognizable ability call, a reaction, or ambient character flavor. Give each category an audience and a concurrency policy. A player should not hear every distant taunt with the same prominence as their own match result.

The audio object graph supports deliberate routing of streams. [Audio objects](https://create.roblox.com/docs/audio/objects) Use that capability to implement a future voice director rather than letting every hero independently demand the foreground. Consider whether a repeated low-priority line should be dropped, replaced or postponed. Postponement is dangerous for action-specific dialogue: a warning delivered after its threat has ended communicates obsolete information.

Create a test script containing several distinct heroes triggering lines nearly together, then repeat it after respawn and spectator entry. Have listeners write down which lines they understood and what action each implied. Check captions against the lines actually selected, not against every requested line. Review whether one hero monopolizes the audible mix because their clips are longer. Keep the identity of the chosen character version explicit in the voice reference record. This is an authoring and scheduling study, not permission to use protected film dialogue as a shipped game asset.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*

<!-- development:bridge -->
## Cross-discipline consequence

[Subtitle lanes and audio independence](../../../11%20UI%20and%20UX/Development%20Studies/UI%20and%20accessibility/Subtitle%20lanes%20and%20audio%20independence.md) — Caption priority should reflect selected audible information and preserve visual alternatives.
<!-- /development:bridge -->
