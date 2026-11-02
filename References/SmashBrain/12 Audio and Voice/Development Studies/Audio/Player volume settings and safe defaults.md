---
title: "Player volume settings and safe defaults"
tags: [development, audio]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Player volume settings and safe defaults

Related: [Discipline index](INDEX.md) · [Ducking with explicit ownership](Ducking%20with%20explicit%20ownership.md) · [Mono speaker cue recognition](Mono%20speaker%20cue%20recognition.md) · [Menus and UI](../../../11%20UI%20and%20UX/SMASH%20Production/Menus%20and%20UI.md)

Audio settings should survive ordinary transitions and remain understandable. Define categories by player intent: music, gameplay effects and voice may deserve separate controls, while a master setting applies above them. A temporary cinematic mix should not overwrite these preferences. A player who deliberately muted music should not hear it return after respawn or a cutscene.

Roblox supports audio routing and processing graphs, which can provide the implementation basis for categories. [Audio objects](https://create.roblox.com/docs/audio/objects) This proposal does not assume that such a mixer already exists in SMASH. Inventory the current legacy and modular routes first, because a disconnected legacy path can bypass the new controls even when the settings UI appears correct.

Validate changes from several states: alter music during combat, mute voice during dialogue, change the master level during a transition, and rejoin with saved preferences where persistence is supported. Check whether preview sounds respect the same settings. Test minimum and maximum control values for abrupt jumps and whether text labels accurately describe the affected audio. Preserve the approved UI visual design while investigating behavior. Critical information must also have a visual explanation, since settings, device limitations or hearing differences can make any sound unavailable. The acceptance condition is consistent player control, not simply moving a slider graphic.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
