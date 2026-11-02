---
title: "Combat UI state before decorative motion"
tags: [research, deep-archive, ui, ux, production]
date: 2026-10-14
status: research-and-proposed-exercises
implementation: false
---
# Combat UI state before decorative motion

## Evidence reviewed

The official [RDC 2024 UI-framework panel](https://www.youtube.com/watch?v=OHqMLEL5QnY) was sampled through automatic captions at 01:12–04:01. The speakers discuss reusable components, state consistency, and differences between React and Fusion. The talk supports considering UI architecture, not automatically replacing an existing framework. Roblox's [UI overview](https://create.roblox.com/docs/ui) documents screen and world containers, layout tools, tweening, and universal styling. This research does not establish which of those systems the current game uses. The [RDC 2021 UX talk](https://www.youtube.com/watch?v=cY1B5_x4RoU) remains a metadata-and-chapter study lead.

A polished combat interface begins with an accurate model of what the player needs to know. For one ability, distinguish ready, aiming, committed, active, recovering, unavailable, and interrupted states. Not every game needs all seven as visible labels, but the presentation should not collapse incompatible states into the same animation. A button that appears ready while an attack is still locked creates distrust. A cooldown that restarts twice because two events arrived can look like a network problem even if the actual ability behaves correctly. Visual smoothness cannot compensate for that disagreement.

## Proposed component study

Create a research specification for a single ability tile. Define its icon, input prompt, availability cue, cooldown indication, and response to confirmation or failure. Then describe which information is authoritative and which is merely a local prediction or presentation. A pressed animation can respond immediately to input, while a hit confirmation may need a different event. Those two responses should not share an identical success flash. This prevents the interface from telling the player that an attack landed when it only began, and it gives designers a clear place to adjust responsiveness without falsifying the result.

Use motion to explain transitions. A small compression can acknowledge a press; a directional fill can show elapsed recovery; a short return to the resting shape can mark availability. The exact durations are proposals to tune with gameplay, not universal values copied from a tutorial. Avoid a long flourish every time a common action becomes ready. Repeated high-energy animation competes with the battlefield and can make the interface feel busy even when the player is doing nothing. Reserve the strongest accent for a meaningful change, such as an ultimate becoming available or a confirmed decisive event.

The crosshair should have a similarly precise contract. A hit marker can respond to a confirmed hit, while a separate, subtle input response can indicate that the weapon or ability fired. The marker's shape and timing should remain readable against both bright effects and dark scenery. If several hits arrive close together, decide whether the marker refreshes, accumulates, or uses a bounded sequence. Do not let every event spawn an independent layer indefinitely. A controlled response can feel energetic while remaining understandable, and it is easier to test than a collection of unrelated tweens.

## Architecture and review

Whether the implementation uses instances directly or a UI framework, keep repeated components driven by a shared state definition. A roster card, ability tile, and settings row should not each invent their own meaning for disabled, selected, or focused. The benefit is not only visual consistency; it makes it possible to test the same interaction across a large roster. A framework can help organize that work, but it does not choose the right states or make the design readable automatically. The archive therefore recommends a small prototype comparison before any migration decision.

The proposed test sequence includes rapid input, cancellation, cooldown expiry during a menu transition, character switching, and a delayed result arriving after the selected hero changes. Inspect whether old effects remain attached to the new state. Also compare a motion-reduced presentation that preserves all essential information. No UI changes or tests were performed during this archive task. The desired deliverable is a compact state table, a component demonstration, and a recording of the edge cases. That evidence is more useful than an attractive idle screenshot because it shows whether the interface remains truthful and stable while the game changes underneath it.

Related: [Animation and production curriculum](Animation%20and%20production%20curriculum%20INDEX.md) · [Media candidate records](../Records/animation_media_candidates.json).
