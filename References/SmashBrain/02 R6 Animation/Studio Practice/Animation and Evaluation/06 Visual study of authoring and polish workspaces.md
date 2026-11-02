---
title: "Visual study of authoring and polish workspaces"
tags: [studio-practice, animation, blender, evaluation]
date: 2026-10-24
status: applied-research-and-bounded-tests
---

# Visual study of authoring and polish workspaces

Related: [Track index](INDEX.md) · [Staged takes](../Animation%20Studio%20Methods/02%20Staged%20takes%20with%20visible%20review%20gates.md) · [Media records](../../../90%20Research%20Archive/Campaigns/Studio%20Practice%20Expansion%202026-10-24/Records/media.json)

This study uses sampled frames from the publicly shared Naughty Dog GDC 2021 motion-matching presentation. The original deck is stored with its slide context. Five embedded clips were extracted for convenient local review; they remain the same footage inside the presentation, not five newly independent sources. Only sampled frames were visually inspected here. No continuous playback, audio review or full-deck viewing is claimed.

The primary source is [Naughty Dog's GDC publication](https://www.naughtydog.com/blog/naughty_dog_at_gdc_2021). Selected slide text describes playback continuity and controlled transition authoring. The authoring/polish clips visibly use a working interface with both a wider motion view and a closer character view. This brief factual capsule does not turn the deck into a complete reprinted tutorial.

## What the selected images actually show

Slide 18 samples at approximately 13.46, 53.85, 107.71, 161.56, 215.42 and 255.81 seconds show the authoring workspace at different stages. Several frames include a distant trajectory/actor region and a closer figure. Slide 19 samples at 18.62, 74.48, 148.96, 223.44, 297.92 and 353.78 seconds likewise retain broad and closer contexts. The sampled body poses and interface regions are visible, but the temporal gaps are too large to judge whether a foot slides or a transition feels fluid. They are useful evidence of review framing, not a cadence analysis.

![Authoring samples](../../../90%20Research%20Archive/Campaigns/Studio%20Practice%20Expansion%202026-10-24/Media/ND-Slide-18-samples.jpg)

![Polish samples](../../../90%20Research%20Archive/Campaigns/Studio%20Practice%20Expansion%202026-10-24/Media/ND-Slide-19-samples.jpg)

## Original production interpretation

For SMASH, keep a comparable pair of review views: one that reveals the root path and support relationship, and one that reveals pose/hand/prop details. A close-up alone can make an action look powerful while the actor skates across the floor outside the crop. A distant view alone can hide bad hand alignment. The views should answer different questions, not exist as decorative extra screenshots.

The original SMASH exercise is to author a start-turn-stop phrase and review it in both contexts. Mark the support changes and intended facing before editing. In the wide view, inspect whether the body travels where the action implies. In the close view, inspect silhouette and the phase relationships between torso, arms and head. Keep the same frame/time labels in both. A disagreement should lead to a diagnosis: a root path, a pose, a timing decision or a projection issue. It should not lead immediately to camera shake or more effects.

## Prompt adaptation

Give Claude a short take and require a two-view defect ledger. Each entry identifies the frame interval, visible symptom, proposed cause and which view establishes the observation. For example, a planted leg appears steady in the close crop but the wide frame shows the root moving beyond it; that predicts a root/support mismatch. Conversely, the path may be coherent while a weapon grip breaks in close view, predicting an attachment or local pose problem. These are hypotheses to test, not facts copied from Naughty Dog's pipeline.

Preserve the source's intended scale of reasoning: professional footage can teach what to inspect without requiring a Roblox project to reproduce its entire engine. R6 cannot inherit a many-jointed human solver literally. Use rigid-limb staging and the project's current animation system. A short bounded diagnostic is useful before any broad movement-system rewrite.

## Remaining review

The local clips can be played continuously in a future task. The next review should choose a short interval, inspect it at its intended playback rate, then sample closely around one identified event. Do not claim that the many minutes between the current stills were watched. The source manifest records download and sampled-review stages separately so Claude can retrieve the right next excerpt instead of reopening the entire 4 GB presentation.
