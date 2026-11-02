---
title: "Translate human and mocap reference into deliberate R6 staging"
date: 2026-10-17
tags: [animation, r6, real-motion, mocap, ai-authoring, sampled-reference]
status: researched-proposed
implementation: false
continuous_viewing: false
audio_reviewed: false
---

# Translate human and mocap reference into deliberate R6 staging

## Evidence and question

What should an AI animator retain when a human performance uses joints that classic R6 does not have? [Rokoko's Sword Fighting 01 demonstration](https://www.youtube.com/watch?v=aJjy6jFzNrs), uploaded 2026-06-29, names Sam and the company's capture hardware in its description. Rokoko's [own website links the same @RokokoMotion channel](https://www.rokoko.com/resources/rokoko-mocap-6-free-martial-arts-animations). Only the demonstration video was downloaded; no motion pack or model was downloaded.

Observed samples: the video presents a performer inset beside an articulated digital figure. At 34.768–35.769 seconds the figure lowers with visibly bent knees and a forward-inclined trunk; the inset also shows a crouched performer. At 36.270–36.770 it rises and raises an arm. The on-screen footer identifies a smoothing setting. These images do not establish calibrated performer/rig synchronization, raw sensor accuracy, or suitability for R6. The digital figure visibly has more articulation than R6.

Evidence sheet: [Performer and articulated-rig comparison](Media/aJjy6jFzNrs/Frames/capture-crouch-33-37.jpg). This was sampled visual inspection, without continuous playback, audio review, capture-data import, or native Roblox testing.

## Original production guidance: turn observation into a specification

Give Claude a concrete observation task before asking for animation code. For each selected source interval, require a short record containing source ID, decoded timestamp, visible body arrangement, uncertain or hidden details, and the intended animation question. “This looks powerful” is not a sufficient observation. “The trunk is inclined while the free arm remains high, and the supporting foot is partly obscured” is useful because it identifies both a visible relationship and a limit.

Next write a target-rig contract. List actual rigid parts, joints, permitted authored transforms, and the movement controller that owns travel. State what is absent: knees, elbows, ankles, wrists, fingers, and an articulated spine. This prevents the model from promising a literal copy of the human pose. The solution must map the performance's priorities onto the available rig rather than fill missing anatomy with invented API behavior.

Use a preservation table with three columns: retain, reinterpret, and omit. Retain major facing changes, event order, contact intention, and readable contrast between compact and extended poses when the move requires them. Reinterpret elbow-dependent guard shapes or knee-dependent crouches through block silhouettes and approved overlap. Omit small finger or wrist detail that the rig cannot express. The table is a proposed creative decision aid, not an automatic retargeting algorithm.

## Intentional overlap is a design tool with a defined purpose

The owner standard explicitly allows upper-leg/torso overlap for the bent-knee illusion. Claude must not reject a correct crouch simply because geometry intersects there. At the same time, it must not generalize that permission into arbitrary clipping. Name the overlap region and its purpose, then inspect the resulting leg silhouette from front, side, and gameplay views. The intended illusion should survive the views in which players will encounter it.

For a proposed crouch adapted from the Rokoko samples, first set a readable torso inclination and target body height. Then adjust forward/back leg pitch and the allowed overlap so the feet remain under the intended base. Do not spread the legs sideways to obtain depth. If the requested depth and planted-foot arrangement cannot coexist on the actual rig, reduce or restage the demand. A written prompt cannot make an impossible geometric constraint valid.

For a kick, keep the owner's anticipation, strike, contact presentation, and recovery requirements visible. Their numerical thresholds are project requirements, not measurements from this capture demo or universal sports laws. Translate frame-based requirements using a declared timeline rate and preserve the original values in the review record. Label any additional timing experiment as proposed. This keeps artistic authority, source evidence, and technical measurement from being blended into one unsupported claim.

## Why direct mocap transfer is only a starting hypothesis

The source demonstration uses an articulated target. A plausible articulated result does not imply a good rigid-R6 result after joint reduction. When multiple source joints collapse into one rigid limb, endpoint paths and silhouettes can change. Therefore assess the result in the target rig before calling the transfer successful. Do not claim a particular importer or retargeter handles this correctly unless it was actually tested with the intended skeleton and asset version.

Separate four possible failure locations. The original performance may not suit the character. The capture may contain errors or filtering effects. The mapping may lose meaningful articulation. The runtime may alter or blend the animation unexpectedly. A twitch in the final game does not identify which layer failed. Ask for an isolated authoring preview, exported/reimported preview, and runtime comparison before rewriting every curve. This note proposes that diagnostic sequence; it has not executed it.

Noise reduction should protect event meaning. A filter that removes high-frequency movement may also soften an intentionally sharp pose change. Compare a quiet interval and a fast interval separately. In the quiet interval, look for unintended oscillation. In the fast interval, look for lost commitment, delayed contact, or an indistinct silhouette. Avoid the instruction “smooth everything” because it gives no rule for what must remain crisp.

## A reusable AI production conversation

First prompt: “Read the relevant Obsidian rules and the selected local source evidence. Return observations with timestamps and uncertainty. Do not write implementation yet.” This stage should identify whether the supplied samples actually contain the needed action. If a kick is hidden by a foreground person, Claude should reject that source for contact analysis rather than inventing its footwork.

Second prompt: “Propose a rigid-R6 pose and support plan. Mark each decision as observed, owner-required, or original. Include an alternative when the human pose depends on unavailable joints.” This creates a reviewable plan. The alternative is especially valuable for deep crouches, two-hand contacts, and high kicks where preserving every landmark may be impossible.

Third prompt: “Implement only within the authorized animation pipeline and current ownership rules, then compare the result against the plan using playback, contact diagnostics, and transition checks.” This is a future production instruction, not permission in this research pass to alter the live game. Keep approved locomotion and UI intact. All effect work follows the non-mesh requirement, with Green Lantern constructs and physical-prop distinctions as documented. Opponent control denial remains G-only.

Fourth prompt: “Report what improved, what failed, which frames show it, and which tests were not run. Revise the smallest responsible layer.” This prevents a broad rewrite from obscuring the actual cause. A list of many references or large media storage does not demonstrate that the model used them. The report must connect a specific observation to a specific authored decision and a visible result.

## Acceptance and remaining limits

Require evidence at three scales: a contact view exposing feet and surfaces, a gameplay view showing readability, and a close view showing pose transitions. Do not let one attractive still substitute for motion review. A numerical helper can flag drift or timeline gaps, but it cannot determine whether a character feels confident, heavy, or stylish.

The six studies in this track are a reference-to-production framework. They do not train model weights, guarantee perfect animation, or certify a future Claude output. Their value is that they make the next attempt easier to inspect and correct. The remaining work is to create and evaluate an actual R6 animation through the authorized project pipeline, with truthful receipts for playback, export, runtime, and visual acceptance.

## Related production notes

- [Owner requirements for crouches and kicks](../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
- [Boxing guard and weight transfer as a readable R6 performance](01%20Boxing%20guard%20and%20weight%20transfer%20as%20a%20readable%20R6%20performance.md)
- [Kicking support rotation and recovery without imaginary knees](02%20Kicking%20support%20rotation%20and%20recovery%20without%20imaginary%20knees.md)
- [Parkour trajectories and changing support for rigid avatars](05%20Parkour%20trajectories%20and%20changing%20support%20for%20rigid%20avatars.md)
- [Preserving snap when smoothing noisy motion](../../Development%20Studies/Animation%20and%20rigging/Preserving%20snap%20when%20smoothing%20noisy%20motion.md)
- [Rest-pose axes as a rig compatibility contract](../../Development%20Studies/Animation%20and%20rigging/Rest-pose%20axes%20as%20a%20rig%20compatibility%20contract.md)
- [A minimal animation round-trip witness scene](../../Development%20Studies/Animation%20and%20rigging/A%20minimal%20animation%20round-trip%20witness%20scene.md)
- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
