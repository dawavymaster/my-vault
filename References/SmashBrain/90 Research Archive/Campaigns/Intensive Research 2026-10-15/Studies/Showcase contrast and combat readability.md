---
title: Showcase contrast and combat readability
tags: [research, vfx, showcase, combat, readability]
date: 2026-10-15
---

# Showcase contrast and combat readability

Related: [Research index](../INDEX.md) · [Earlier TikTok studies](TikTok%20showcases%20and%20layered%20effects.md) · [Showcase brief](../Prompts/Showcase%20driven%20VFX%20brief.md)

This study adds two downloaded finished-effect previews and a third browser-only observation. Each downloaded clip received twelve overview samples and twelve closer interval samples. These are still-image studies, not continuous playback, audio review, source-code inspection, or a benchmark. A preview can demonstrate attractive shapes while leaving its multiplayer behavior entirely unproven. The observations are deliberately short; the longer exercises below are original proposals for SMASH rather than descriptions of hidden source implementation.

## Reference A: tower defense unit effects

[Creator post](https://www.tiktok.com/@yuritowerdefense/video/7589358460123303181) · [Local video](../Media/TikTok/7589358460123303181.mp4) · [Overview](../Evidence/7589358460123303181-showcase-sheet.jpg) · [11.0–13.2-second detail](../Evidence/7589358460123303181-unit-detail-sheet.jpg)

The 11.0–11.4-second samples show a small figure with compact pale marks over a gray grid. By 11.6 seconds, large red and orange curved forms occupy the foreground. Across 11.8–13.0 seconds, narrow straight strokes, wider curved bands and pale red star-shaped accents overlap. Their different widths keep the image more varied than a uniform cloud. At 13.2 seconds, much of this large surrounding structure has disappeared, exposing figures and the grid again. Other overview samples show magenta vertical effects, a bright orange horizontal form and a closer character presentation. The top logo and bottom promotional text obscure parts of the video. This is a useful shape-and-contrast reference, but the samples do not establish its actual hitbox, particle count, construction method, frame rate or competitive fairness.

## Reference B: Jujutsu-style effect preview

[Creator post](https://www.tiktok.com/@ein_mayo/video/7691303818155298050) · [Local video](../Media/TikTok/7691303818155298050.mp4) · [Overview](../Evidence/7691303818155298050-showcase-sheet.jpg) · [6.0–8.2-second detail](../Evidence/7691303818155298050-orb-detail-sheet.jpg)

At 4.68 seconds, a dark circular center sits inside an orange-red surrounding form. At 6.0–6.4 seconds, a small avatar stands inside a warm bright effect; 6.6 seconds is darkened. At 6.8 seconds, the avatar is visible against the grid. A pale violet sphere appears in front of it by 7.0 seconds. From 7.4 through 8.2 seconds, a nearly white central mass hides much of the torso, surrounded by purple edging and thin curved accents. Later overview samples expose a wide pale ground pattern and then the mostly clear stage. The caption advertises a template, but no advertised code or Discord material was retrieved or executed. The visible comparison is useful: a dark center preserves internal contrast, whereas a large white center can erase character information.

## Reference C: celestial bundle preview

[Creator post](https://www.tiktok.com/@rrmarr_123/video/7661308417771916566)

A single browser frame at the displayed 00:19 of 00:23 showed a dark avatar above a luminous yellow form, with blue and purple accents against a muted background. A product card occupied the upper portion. This supports a limited observation about warm/cool separation and presentation layout only. The native download returned an empty JSON file; the browser media-download attempt also failed. No local video is counted, and the clip is not classified as a sampled local study. Do not infer a complete animation sequence from this one frame.

## Original SMASH exercise: preserve the powerful shape while restoring the fight

Build an isolated research plan for a red energy strike with three visual layers. The primary layer carries direction: one broad curved form with a definite origin and endpoint. The secondary layer carries contact: a compact burst that appears at the confirmed impact location. The tertiary layer carries energy: a few fine streaks whose lifetime ends before the next important player decision. This is a proposed decomposition, not a claim about how Reference A was authored. Follow the owner’s approved geometry-led effect style when choosing the primary form. A transparent accent is useful only when it improves the silhouette or timing.

Begin the plan by drawing the view from the normal combat camera. Mark the attacker, intended target and nearest plausible third player. Reserve a corridor through which the target’s body remains identifiable. If the main arc fills that corridor, adjust its cross-section, angle or distance from the camera before adding opacity tricks. A cinematic close-up can tolerate a more abstract composition than an interactive fight. Treat those as separate presentation contexts with explicit camera ownership, not one giant effect reused indiscriminately.

Describe the attack as a timed sequence with a start state, directional commitment, contact emphasis and recovery. These are presentation phases, not permission to alter damage or control windows. Give every layer an independent end condition. The main arc should finish its travel and clear; the impact accent should collapse or dissipate; the small particles should stop emitting and complete their short tails. Do not leave a glowing ring active just because the ability animation is still blending out. The combat team needs a predictable answer to when the visual obstruction is gone.

For an ordinary X, C, V or M1 action, the enemy response must remain cosmetic unless existing approved behavior says otherwise. A hit flash, small upper-body pose response, material accent or directional spark can communicate contact while controls remain available. Only G abilities may stun or knock down under the project rule. Existing approved knockback or slowdown should be checked against current Studio code rather than rewritten from this research. A montage of other games is not evidence that SMASH should inherit their control denial.

Make a deliberate brightness budget. Choose where the brightest small area belongs: usually the impact or emission point. Keep surrounding forms visibly darker enough to preserve their edges. A fully white shape can serve as a short punctuation mark, but a large white shape held through the entire action turns a designed effect into a screen obstruction. The test question is practical: can a player identify which direction the target moved immediately after the hit? If not, lower the area or duration of the white region before adding more camera shake.

Use color to support shape rather than carry all meaning. A red arc and a red damage zone need different silhouettes if they communicate different threats. A colorblind player, a low-brightness display and a bright map can all reduce the usefulness of hue. Make the area boundary, travel direction and timing understandable through geometry, spacing and motion. For a proposed preview, include a grayscale frame and a thumbnail view alongside the full-color version. These are review aids, not substitutes for testing the actual game on target devices.

Avoid tracing every attractive stroke from the reference. In a crowded battleground, several players may use effects at once. Three large curved bands per attacker become twelve when four attackers overlap, before contact sparks or map debris are included. Specify a degradation order for cosmetic layers: remove distant fine streaks first, reduce secondary debris next, preserve the attack’s main direction and confirmed contact cue longest. Do not reduce authoritative hit detection or change a player’s ability outcome when lowering visual quality.

The reference stage is a plain grid. SMASH maps have walls, rooftops, foliage, silhouettes and changing illumination. Plan review views at a wall, on a stair, near a ledge and across a cluttered backdrop. A ground ring that looks clean on a flat plane may intersect a step or appear suspended above broken terrain. Decide whether the proposed effect projects onto the actual surface, uses several local pieces or deliberately floats. Document that decision. Do not quietly scale the gameplay radius to hide a rendering defect.

## Original comparison protocol

Prepare three visual candidates sharing the same proposed timing and occupied volume. Candidate A emphasizes a dark core and luminous edge. Candidate B emphasizes an opaque geometric body with sparse sparks. Candidate C emphasizes a thin silhouette and a short contact flash. The purpose is to compare readability, not to choose whichever uses the most layers. Evaluate each from attacker, victim and bystander views. Record which pose and direction remain readable at anticipation, peak and recovery.

For each candidate, request one clean stage preview and one representative gameplay capture in any future authorized implementation. Keep the camera, map lighting, distance and number of simultaneous effects consistent. Record actual device and graphics settings. A high-quality offline render should remain labeled as such; it does not prove the Roblox version has the same materials or performance. A Studio viewport alone does not prove the effect is synchronized for other clients.

The final research recommendation is a reusable decision rule: protect the information that the player needs at the same moment that the effect is most exciting. Shape variety and strong contrast are valuable. Their value is lost if the target, attack direction or recovery becomes unreadable. The next useful experiment is a controlled comparison of those properties with the current SMASH camera, performed only under a later implementation request.

<!-- knowledge:concepts -->
## Knowledge connections

Focused production notes derived from this research; the evidence scope above remains unchanged.

- [Effect phases and primary shapes](../../../../14%20Studio%20Production/Knowledge/Concepts/Effect%20phases%20and%20primary%20shapes.md) — What should the player understand before during and after an effect?
- [Screen occupancy and combat readability](../../../../14%20Studio%20Production/Knowledge/Concepts/Screen%20occupancy%20and%20combat%20readability.md) — How much spectacle can fit before opponents disappear?
<!-- /knowledge:concepts -->
