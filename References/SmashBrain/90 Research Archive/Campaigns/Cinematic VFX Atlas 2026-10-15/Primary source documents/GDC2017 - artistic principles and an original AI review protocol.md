---
title: "GDC2017 - artistic principles and an original AI review protocol"
tags: [research, source-study, vfx, animation, ai]
date: 2026-10-16
evidence: sampled-frames-and-source-text
implementation_tested: false
---

# GDC2017 - artistic principles and an original AI review protocol

## Evidence actually examined

The saved talk is 3,634 seconds long. This session inspected 23 sampled video frames, read automatic-caption text across 500–3,634 seconds and part of the opening around 15–172 seconds, indexed the 101-page source PDF, and visually inspected PDF pages 45, 69, 82 and 94. This is not continuous viewing or audio review. Caption names and punctuation are unreliable; the source title slide supplies the presenters' names. The PDF's internal title metadata is stale and does not identify the actual presentation correctly.

## Concise source account

Jason Keyser and Hadidjah Chamberlin's GDC2017 presentation connects effect design to gameplay, shape, contrast, color and timing. The timing discussion includes anticipation, squash and stretch, easing and secondary action. Page 45 compares three orange projectile images with grayscale insets: one is faint, one fills much more of its route with brightness, and one concentrates brightness nearer the leading region. Page 82 presents different intensity curves for a missile, explosion, blinking light and portal. Page 94 compares three event envelopes. These figures demonstrate alternative distributions of visual emphasis; they do not specify SMASH timings. Page 69 contains four labeled animation panels whose rendered PDF content is mostly black. The PDF cannot establish their motion. The sampled video supplies additional visible examples, but isolated frames cannot establish exact onset, peak or decay durations.

## Original translation into a production brief

Begin a new effect with a sentence about what the audience needs to understand. For a cinematic handoff, that could be: energy leaves this hand, follows this route, and changes this visible destination. Keep that sentence distinct from an implementation choice such as a curve, particle emitter or mesh. An AI can construct any of those representations while still failing to communicate the sentence. The review must therefore inspect the intended meaning before it praises technical complexity.

Use three independently editable envelopes in the first brief: formation, transport and consequence. Each has a start, an active interval and an ending. Define which visible object owns each envelope. A local hand contour may finish before a traveling ribbon, while the destination cue may begin only after arrival. These are proposed design choices for a controlled prototype. They are not timings measured from the talk, and a purely cosmetic interval does not authorize damage or opponent immobilization.

Ask for a baseline with one primary shape and no secondary noise. Save the camera, seed, parameter manifest and script. Then request exactly one variation. Useful variables include the distance between secondary strands, the timing of a release, or the decay order of layers. If the model also changes camera, exposure and color, reject the comparison as inconclusive and ask it to restore the fixed conditions. A revision should answer a question, not merely look different.

The executed procedural motion lab illustrates this discipline. Its first ribbons merged into a pale leaf-like silhouette. A geometry-only revision increased secondary centerline separation, and the reviewed images at 0.50 and 0.75 seconds showed clearer gaps. The resulting three-pronged appearance also changed the apparent material. That is useful evidence for further design, not proof that the new effect is finished. No contact cue, alternate-camera study or Roblox runtime result was produced.

## Review protocol for the next actual effect

First review normal-speed playback against a quiet background. The current GDC source study did not provide that form of review, so it cannot substitute for this step. Ask a reviewer to identify the origin, travel direction and result without labels. Then inspect matched frames around the first misunderstanding. Separate the observed failure from the proposed repair: “the hand is covered at release” is an observation; “reduce the local contour width” is one possible intervention.

Next compare bright and dark backgrounds, then the intended participant and wider spectator views. A primary shape that reads in one composition may overlap another character in the second. Retain the failed view in the evidence bundle. For cinematic adaptation, also compare the moment immediately before the effect appears and after it clears. Those boundaries often expose a discontinuity hidden by the strongest glow.

Finally validate the technical contract independently. Check deterministic parameters, object cleanup, cancellation behavior and the actual target engine representation. The offline lab's numerical checks concern its own analytic model; they are not measurements of network synchronization, mobile frame time or a live Forge effect. For SMASH, only G may impose stun or knockdown. Cosmetic spectacle must not introduce hidden anchoring, forced movement or input suppression as an implementation shortcut.

## AI task template

Provide the intended visual sentence, source observations, fixed camera and a small parameter table. Request one baseline, one controlled variation, editable source, timestamped previews and a list of failed checks. Require the model to state which claims came from inspected images, which came from documentation and which remain hypotheses. The review question should be specific enough that a bad result can fail it. Save rejected candidates when they explain a tradeoff; do not multiply vault notes for identical outputs.

## Sources and local evidence

- [Official GDC Vault talk page](https://gdcvault.com/play/1023943/Visual-Effects-Bootcamp-Artistic-Principles)
- [Official presentation PDF](https://media.gdcvault.com/gdc2017/Presentations/Chamberlin_Keyser_ArtisticPrinciplesVFX.pdf)
- [Saved PDF](GDC2017%20Artistic%20Principles%20of%20VFX.pdf)
- [Automatic captions, not an approved transcript](GDC2017%20automatic%20English%20captions.vtt)
- [Page 45](Figures/GDC-page-45.png), [page 69](Figures/GDC-page-69.png), [page 82](Figures/GDC-page-82.png), [page 94](Figures/GDC-page-94.png)
- [Sampled video contact sheet 1](../Frames/-L2JvngkkWw/contact-1.jpg) and [sheet 2](../Frames/-L2JvngkkWw/contact-2.jpg)
- [Executed procedural motion experiment](../../../../02%20R6%20Animation/Cinematic%20Atlas/Procedural%20motion%20lab/INDEX.md)
- [Cutscene performance exercises](../../../../01%20Cutscenes/Cinematic%20Atlas/Cutscene%20performance%20exercises/INDEX.md)
- [Verified authoring tools](../../../../13%20Tools%20and%20Plugins/Cinematic%20Atlas/Authoring%20tools/INDEX.md)
- [Source evidence record](../Records/session02-gdc-review.json)
- [Atlas index](../INDEX.md)
