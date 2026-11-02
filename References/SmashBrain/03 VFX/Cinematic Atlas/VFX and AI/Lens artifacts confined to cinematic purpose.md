---
title: "Lens artifacts confined to cinematic purpose"
tags: [research, vfx, visual-design]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Lens artifacts confined to cinematic purpose

**Source basis:** ColorGradingEffect is a class-specific exception: its reference requires Lighting. Do not generalize Camera parenting from other post effects to every class. [Roblox ColorGradingEffect reference](https://create.roblox.com/docs/reference/engine/classes/ColorGradingEffect)

The broader [PostEffect reference](https://create.roblox.com/docs/reference/engine/classes/PostEffect) describes general effect placement; check each concrete class before building a camera-scoped adapter.

Lens-like treatment can make a power feel intense, but it can also distract from the event that caused it. Decide which camera is meant to experience the artifact and why. A brief bloom response can emphasize a luminous release; shallow focus can isolate a hand or object in a controlled shot. A decorative streak placed across the screen may resemble a lens flare, but it is still authored imagery rather than evidence of a physically simulated camera system.

Write a shot-specific effect contract: trigger, camera owner, intended focal subject, maximum visual duration and restoration behavior. Keep the ordinary gameplay camera and approved UI outside incidental redesign. The effect should support a cutscene beat already justified by the action. Avoid adding full-screen blur merely because a reference contains dramatic depth of field; the reference may rely on a fixed camera and an audience that does not need to aim or react during the shot.

A failure occurs when a camera-local treatment survives the cut and obscures normal combat. Another is assuming every post-processing class follows the same parenting or composition rules. The current class reference should govern the exact implementation, because broad guides can omit exceptions. Multiple overlapping effects also need a deliberate ownership policy; removing one cinematic must not erase another legitimate effect or leave the player with an unintended permanent color shift. Low-quality rendering can change the appearance, so a vital cue cannot depend solely on the treatment.

For a proposed review, compare the shot with and without the artifact, keeping the underlying animation and lighting fixed. Ask whether the viewer finds the contact or merely notices the screen effect. Inspect the final cinematic frame and first gameplay frame together for a clean return. Include interruption during the brightest moment and camera replacement after respawn. Record the exact class and owner only after current documentation and installed behavior are checked. The deliverable is a bounded visual proposal with a recovery plan, not permission to globally change SMASH's camera style.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Luminous cores with readable internal structure](Luminous%20cores%20with%20readable%20internal%20structure.md) · [Continuity between cinematic effects and gameplay effects](Continuity%20between%20cinematic%20effects%20and%20gameplay%20effects.md) · [AI critique packets that separate observation from edits](AI%20critique%20packets%20that%20separate%20observation%20from%20edits.md) · [Existing study: Lighting responses for Gotham and Metropolis effects](../../Development%20Studies/VFX%20production/Lighting%20responses%20for%20Gotham%20and%20Metropolis%20effects.md)
