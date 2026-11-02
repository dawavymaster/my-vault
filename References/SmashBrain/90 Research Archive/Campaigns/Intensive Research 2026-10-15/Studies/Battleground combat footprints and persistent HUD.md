---
title: "Battleground combat footprints and persistent HUD"
tags: [research, arena-fighter, vfx, ui]
date: 2026-10-15
---

# Battleground combat footprints and persistent HUD

Related: [Research index](../INDEX.md) · [Evidence ledger](../Records/session7_samples.json) · [Approved UI direction](../../../../11%20UI%20and%20UX/SMASH%20UI/UI%20direction%20-%20Inked%20Steel.md)

## Source and evidence

Reference: [NotABaldHero — Garou gameplay in The Strongest Battlegrounds](https://www.youtube.com/watch?v=geV2BVcCsm8). [Local video](../Media/Tutorials/geV2BVcCsm8.mp4), [overview](../Evidence/geV2BVcCsm8-s7-overview-sheet.jpg), [14–20-second action samples](../Evidence/geV2BVcCsm8-s7-close-combat-effect-sheet.jpg), and [406–411-second action samples](../Evidence/geV2BVcCsm8-s7-directional-attack-sheet.jpg). Forty-eight timestamped stills were inspected. The source was uploaded on 2025-10-03 according to downloaded metadata. It is player-posted edited footage, not a verified current build, a developer performance report, or an independently observed live match.

The title's claim that this is the best gameplay is promotional wording, not a research finding. The search originally sought ranked footage, but the selected images show a populated shared arena with multiple figures and a champion display; they do not establish a ranked match. Several frames contain editing overlays, including a Superman illustration late in the video. That illustration is not evidence that Superman is playable in this game. This source distinction prevents attractive video editing from being mistaken for an in-game feature.

## The readable combat stage

The arena's visible floor is broad, gray, and mostly low in texture contrast. Tile lines provide scale and direction. Raised green areas, trees, benches, walls, and distant figures create a recognizable public-space setting without filling the center with detailed surface patterns. The player and nearby opponent occupy relatively small portions of the frame. This makes the effect footprint important: a concentrated colored event can identify a contact point even when the character's individual hand pose is too small to study reliably.

The overview shows blue close-combat effects, scattered gray debris, a distant red-orange burst, and periods with little effect activity. These quiet periods matter. The screen is not continuously saturated with the same level of glow. A distant explosion can be visually large while the local player's area remains comparatively clear. The map's muted ground helps separate blue energy from the environment. This observation does not establish whether the game performs well on lower-end hardware; it explains why the visible composition is relatively easy to parse.

## Targeted close-combat sequence

At approximately 14 seconds, blue energy is concentrated around two nearby figures. Several following samples show close overlap and a short bright contact accent. Around 15.6 seconds, pale curved streaks occupy a narrow region beside the bodies. At 16.4–16.8 seconds, a line of gray fragments follows their direction across the ground. Around 17.6 seconds, a tall blue vertical burst rises from a localized patch of debris. Subsequent samples show a lower blue aura, airborne fragments, and the figures separating toward the edge of the platform.

The later targeted interval offers another angle on a similar visual vocabulary. Early samples show a character moving across an open gray area. Around 408.3–408.7 seconds, a narrow trail and fragment line connect the current body position to the previous path. Around 409.3–410.3 seconds, a circular blue effect grows around the close interaction, with debris distributed nearby. By 411 seconds, the camera is looking down on gray fragments and separated bodies with much less bright blue coverage. Exact hit timings, input events, and recovery windows cannot be recovered from these spaced stills.

The combination of a directional trace and a localized endpoint creates a useful cause-and-effect relationship. The trail says where movement happened; the concentrated burst says where the important event occurred. Debris extends the event's presence after the brightest light has diminished. This can make an attack feel substantial without keeping its maximum brightness on screen for the entire recovery. It is a visual interpretation, not a claim about the source's particle system, mesh count, raycasts, or physics implementation.

## Persistent HUD and attention

The bottom-center interface retains a horizontal red meter and a compact row of four ability regions across the sampled fights. Their visual states change while their overall location remains stable. Small controls occupy the top edge, while a health-like bar is visible at the upper right in several frames. The central fight remains mostly free of large instructional panels. This stability is valuable because the player can glance toward a known region rather than search for a moving cooldown display.

Do not copy the source's exact meter, type, spacing, or key mapping into SMASH. The approved Inked Steel and Theme 089 direction remains the baseline. Transfer the principle of persistent location and restrained state change. An ability becoming unavailable should communicate that change inside its existing card. A major activation can receive a stronger local accent without moving all four cards or covering the crosshair. The source does not prove mobile or controller accessibility, and the small labels need their own readability test at the target display size.

## Applying the effect hierarchy to SMASH

For an existing regular attack, separate the effect into an origin cue, a directional cue where needed, a contact cue, and a short residual layer. The origin should agree with the active hand or weapon attachment. The directional cue should follow the actual intended action rather than an arbitrary screen-space diagonal. The contact cue should appear where the authoritative hit is represented. The residual layer can carry dust or small fragments, but it should not keep advertising a damaging area after the gameplay event has ended.

Do not import the source's apparent control locks, knockdowns, or combo structure. SMASH's current rule allows stun and knockdown only on G abilities. A regular attack can still feel responsive and weighted through a clear pose, local impact, sound in a future audio pass, and an appropriate non-disabling visual response. This study did not review audio. It also does not authorize changing approved locomotion or adding camera capture to ordinary attacks.

## Animation and technical questions

Before adding a blue trail to an attack, inspect the animation without effects. Does the torso lead the action coherently? Does the planted foot remain stable? Does the weapon or fist travel toward the represented contact? Does recovery blend into the existing state without a visible pop? If these fail, a larger effect would hide rather than solve the problem. The small figures in this source are not sufficient evidence for a detailed foot-sliding assessment, so no claim is made that its underlying animation is flawless.

Roblox animation markers can trigger presentation events at named points on a track. This is a useful mechanism for aligning local effects with an animation, but a client marker should not be treated as independent proof that gameplay damage is valid. The latter is a proposed architecture requirement for SMASH, separate from the API description. [Official animation-event documentation](https://create.roblox.com/docs/animation/events). Inspect the actual project event flow before choosing where an effect should originate or replicate.

## Proposed acceptance exercise

Capture the same authorized attack against a stationary target, a moving target, and a missed target. Include one case near an arena edge and one with another player's effect nearby. Check that the path cue, contact cue, and residual debris remain distinguishable. Then disable decorative debris and compare clarity and measured cost. The best version is not automatically the one with the most fragments. Keep the minimum layers that preserve the intended force and identity.

The reference supports a specific quality target: a quiet enough arena, a stable enough HUD, and a bounded enough effect footprint that the player can understand the fight. It does not establish current balance, latency, complete animation quality, or performance. No live SMASH changes or runtime tests were performed. Future implementation should use these observations to ask better questions, then verify the result under ordinary gameplay conditions rather than only in a staged showcase.
