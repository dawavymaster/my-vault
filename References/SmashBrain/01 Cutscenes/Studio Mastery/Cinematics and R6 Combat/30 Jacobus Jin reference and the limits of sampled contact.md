---
title: "Jacobus Jin reference and the limits of sampled contact"
date: 2026-10-25
tags: [smash-universe, cinematics, r6-animation, studio-mastery]
---

# Jacobus Jin reference and the limits of sampled contact

## What was actually inspected

The official Eric Jacobus video, Real Life Tekken — JIN KAZAMA's Karate, was downloaded as a video-only reference. Four sheets contain 48 sample slots representing 43 distinct timestamps. They include an overview, two 0.2-second sequences, and a denser 44.15–44.70 departure inspection at 0.05-second intervals. No continuous playback or audio was reviewed. The human performance and displayed Tekken inset are not a verified engine timing comparison.

At 3.8 seconds the camera setup changes; 4.2–4.8 show changing orientation through a turning kick; 5.0 begins another setup. Low stances appear at 43.6 and 44.2. The dense sheet shows a compact airborne shape at 44.50–44.60, followed by visible leg extension at 44.65–44.70. These samples clarify phase order without proving the exact release instant. The 45.2 frame belongs to a new labeled move and cannot establish the prior move's completed recovery. Motion blur and omitted frames remain limits.

## Why this is useful to an R6 animator

The footage provides a way to stop treating “anime kick” as one universal action. A turn, a jump and a stationary leg extension have different preparation and support requirements. The useful observation is the organization of the body around the task. The human has knees, elbows and a flexible spine; the game character does not. Therefore the target is a convincing rigid-body interpretation, not a one-to-one transfer of joint angles.

Choose one clearly bounded source move before authoring. Use the visible edit changes and labels to mark the interval. Never calculate velocity across a camera cut. Keep a source-time column separate from the proposed animation frame column. If a sample misses the instant of release, write “release occurs within this interval” and acquire more frames before deciding a contact key. Honest uncertainty is better than a falsely precise foot plant that produces sliding.

## Original exercise: a jump kick that retains its support story

Use the 43.6–45.0 interval as an inspection target, not a finished timing template. Begin with a side-view R6 blockout and a fixed ground grid. Mark five proposed events: gather, final ground support, clear airborne separation, attack extension and intended landing. The final event is an original design decision pending additional source review because the sampled source does not prove the completed landing.

At the gather, let torso inclination and whole-leg angle create a directional commitment. At departure, ensure the ground-supported pose and the first airborne pose agree about travel direction. During the airborne phase, move the whole body along a legible path rather than raising a leg while leaving the root at walking height. At extension, keep the attack line and the opponent's location visible. At landing, choose a recoverable body orientation before adding a celebratory pose.

Use the same contact logic for all approved blocky R6 heroes. Do not add hidden knee joints to match the human chamber. If a straight rigid leg cannot reproduce the human folded silhouette, preserve the jump, target direction and balanced landing with a different legitimate R6 shape. Do not convert the owner's distinct high-jump spinning haymaker into this kick; this is a mechanics exercise, not a moveset replacement.

## Review questions and failure repair

Can the reviewer identify which foot last supported the actor? If not, slow the diagnostic playback or expose the feet with a neutral camera. Does the body move toward the attack before its visible extension? If not, inspect root travel rather than increasing limb speed. Does a floor shadow imply grounded contact while the actor is airborne? Correct the lighting or shadow treatment only after verifying geometry; avoid using the shadow to fake a plant.

A drifting foot can be caused by an intended pivot, a released support or a genuine mistake. Label the state before fixing it. A pose held on one source sample does not prove the performer held it for the entire 0.2-second gap. Acquire denser samples or continuous review before copying timing. The next research pass should inspect the full source interval continuously and locate a complete landing in a move with uninterrupted coverage. Until then, this note supports pose and phase questions, not a claim of perfect timing reconstruction.

## Sources and local evidence

- [Eric Jacobus — Real Life Tekken JIN KAZAMA's Karate](https://www.youtube.com/watch?v=T6wnbfVDmVE) — video-only download and sampled visual review; no continuous playback or audio.
- [overview sampled contact sheet](Media/T6wnbfVDmVE-overview-sheet.jpg)
- [first-combo sampled contact sheet](Media/T6wnbfVDmVE-first-combo-sheet.jpg)
- [side-kick sampled contact sheet](Media/T6wnbfVDmVE-side-kick-sheet.jpg)
- [departure detail contact sheet](Media/T6wnbfVDmVE-departure-detail-sheet.jpg)
- [Exact sample receipt](Records/session003-video-samples.json)

Related:

- [Foot contacts and landing receivers for rigid R6](05%20Foot%20contacts%20and%20landing%20receivers%20for%20rigid%20R6.md)
- [Translate flexible reference poses into rigid R6](29%20Translate%20flexible%20reference%20poses%20into%20rigid%20R6.md)
- [Separate trajectory shape from timing and body twist](31%20Separate%20trajectory%20shape%20from%20timing%20and%20body%20twist.md)
- [Lane index](INDEX.md)
