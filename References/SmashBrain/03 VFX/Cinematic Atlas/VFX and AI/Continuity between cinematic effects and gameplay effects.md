---
title: "Continuity between cinematic effects and gameplay effects"
tags: [research, vfx, visual-design]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Continuity between cinematic effects and gameplay effects

**Source basis:** Riot discusses gameplay clarity in relation to effects and rendering. The cinematic handoff below is a proposed SMASH production contract. [Riot — VALORANT shaders and gameplay clarity](https://www.riotgames.com/en/news/valorant-shaders-and-gameplay-clarity)

A cinematic can enlarge an energy effect for composition, but returning to gameplay should not feel like switching to an unrelated power. Preserve a few continuity anchors across the cut: source location, dominant color relationship, direction of flow and current phase. The cinematic version may use richer internal detail while the gameplay version prioritizes readable space. The transition is a handoff between representations of the same event, not a second activation.

Define a shared event description independent of the camera. It should identify the active source, phase, orientation and remaining meaningful lifetime. The cinematic shot can interpret those facts with additional presentation, while the gameplay view consumes the same state with fewer optional layers. Avoid resetting the whole effect when the camera returns. A charged construct should not suddenly rebuild from nothing, and an already completed impact should not flash again merely because the ordinary view became visible.

The failure case is matching the cut only by color while the effect's scale, rotation and temporal phase all jump. Another is keeping a cinematic-only opaque layer active in normal play, where it hides opponents. Prepare a deliberate exit state rather than relying on every layer's independent lifetime. Preserve the approved camera return, locomotion and UI. Any control effect remains governed by the accepted G action, not by the length of the cinematic's decorative tail.

For future review, place the last cinematic frame beside the first gameplay frame, then play the transition repeatedly at normal speed. Mark the same source and contact landmarks in both. Compare a successful finish, an interrupted cutscene and an observer who never entered the cinematic camera. The observer should see a coherent current event without obsolete startup replay. Record which layers are shared, substituted or removed, and why. This creates an actionable bridge between cutscene art and ordinary combat presentation while avoiding the false claim that a spectacular rendered shot is automatically a deployable runtime effect.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Phase portraits for charging resonance](Phase%20portraits%20for%20charging%20resonance.md) · [Interrupted effect endings as authored states](Interrupted%20effect%20endings%20as%20authored%20states.md) · [Lens artifacts confined to cinematic purpose](Lens%20artifacts%20confined%20to%20cinematic%20purpose.md) · [Existing study: Quality tiers that preserve phase and threat meaning](../../Development%20Studies/VFX%20production/Quality%20tiers%20that%20preserve%20phase%20and%20threat%20meaning.md)
