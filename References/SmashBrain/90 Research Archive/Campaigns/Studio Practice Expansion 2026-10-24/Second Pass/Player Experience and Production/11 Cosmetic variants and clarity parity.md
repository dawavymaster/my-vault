---
title: Cosmetic variants and clarity parity
date: 2026-10-24
tags: [smash, studio-methods, cosmetics, clarity, fairness]
type: applied-study
source_mode: primary-article-text
implementation: false
---

# Cosmetic variants and clarity parity

[Riot's Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/) supplies the professional readability context; its bounded summary and prior use are recorded in [Sources](SOURCES.md). The following is an original SMASH acceptance protocol for cosmetic changes. It does not claim Riot uses this exact protocol, and it does not authorize new paid items or changes to the current economy.

A cosmetic variant should be reviewed as a change to information, not merely as a change to appearance. Its silhouette, brightness, sound, trail, timing, and environmental contrast can alter what opponents perceive. Even when damage and collision remain identical, a harder-to-read warning can affect the experience. Define the baseline information contract first: which pose communicates startup, which shape marks reach, which cue confirms impact, and which ending communicates recovery. Then test whether the variant preserves those meanings.

Create a paired comparison rather than reviewing the new variant alone. Capture or specify the same action, camera, background, distance, and lighting for the baseline and variant. Keep implementation versions consistent. Compare the start, threat peak, contact, and settle separately. A visually attractive effect can preserve the peak while losing the startup. A darker costume can retain frontal readability while losing the silhouette against a particular map. These are distinct failure cases and should not be hidden inside a single aesthetic score.

For a hypothetical Iron Man armor variant, the repulsor charge might change color and surface treatment. The review should preserve a recognizable direction and commitment cue, not demand that every pixel remain identical. If the new effect blooms into a much wider apparent blast, opponents may infer a different reach. If it becomes subtle at low quality, they may miss the warning. A good variant can be artistically distinct while keeping the same functional envelope. The exact tolerance requires tested evidence, not a universal number invented in this note.

Include reduced-quality and unfavorable-background cases. A cosmetic that works only in its promotional lighting has not passed an arena review. Use bright sky, dark ground, visually busy walls, and common camera distances where relevant. Also inspect color-independent structure: shape, motion, value contrast, and sound relationship. Do not rely only on a hue difference to communicate hostility or readiness. Any accessibility option proposed here must preserve essential threat information and respect the approved interface.

Review perception from both sides of the interaction. The owner may enjoy elaborate first-person or close-camera decoration that is distracting to an opponent or observer. Consider whether some presentation can be local without altering gameplay meaning. Such separation is a proposed design option requiring implementation review, not a claim about current networking. If observers see a simplified effect, it must still communicate the relevant danger. Do not remove essential warning geometry merely to save rendering cost.

Use a clear change classification. Material-only adjustments can have contrast risks. Silhouette changes can have recognition risks. Animation changes can have timing and contact risks. Effect changes can have range and occlusion risks. Sound changes can have detection and identity risks. A production team should choose review depth based on the affected information, not the label cosmetic. An automated file check can verify dependencies but cannot judge whether an opponent reads an attack correctly; human or carefully designed perception review remains necessary.

Failure signatures include variants whose warnings disappear earlier, effects that seem to reach farther, a hero becoming difficult to identify at normal distance, and low-quality settings removing a unique cue. Pass when the paired evidence preserves the defined gameplay meanings across the selected conditions. Fail if the approval consists only of a beauty render or the owner's camera. Record conditions not tested, because an incomplete environment matrix should not be reported as universal parity.

**Claude production prompt:** Compare this cosmetic against its approved baseline using identical encounter conditions. Identify functional information carried by pose, silhouette, VFX, and sound. Preserve artistic identity while testing startup, reach, contact, and recovery meaning. Separate aesthetic preference from fairness concerns. Provide paired review cases and leave unobserved configurations marked untested.

## Related

- [Threat maps](01%20Threat%20maps%20and%20approach%20angles.md) defines the visible reach promise.
- [Cue arbitration](09%20Cue%20arbitration%20under%20combat%20load.md) evaluates combined presentation.
- [Release stabilization](16%20Release%20stabilization%20and%20reversible%20decisions.md) handles regressions after presentation changes.
- [Index](INDEX.md)
