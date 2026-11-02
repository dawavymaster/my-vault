---
title: "An AI review loop that produces falsifiable art decisions"
tags: [research, vfx, authoring-tools, ai-workflow]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# An AI review loop that produces falsifiable art decisions

Related: [Authoring tools index](INDEX.md) · [VFX Production Specialist](../../../14%20Studio%20Production/Agents/VFX%20Production%20Specialist.md)

## Define a decision the reviewer can actually make
The useful question is not whether an effect looks triple-A. Ask whether a named visual intention survives a specified camera and phase. For example: during the release, can an observer identify the source, direction and contact point of a green construct strike? This can be tested with evidence. A general request for more polish tends to reward added glow and detail even when those changes obscure the move.

SceneCraft's published abstract describes a loop from spatial plan to Blender code to rendered-image feedback. That is evidence that structured generation and visual review have been studied together. It does not establish an installed SMASH tool, nor does its scene-generation result certify a combat effect. The workflow below is an original proposal for the existing authoring process. [SceneCraft](https://arxiv.org/abs/2403.01248).

## Build the review packet around a comparison
Give the reviewer the intended character identity, a short phase description, the precise artifact revision and two comparable captures. Include the same gameplay camera, target scale and background for both. Label whether the evidence is a still, sampled frames or continuous playback. If only two stills are supplied, the reviewer may assess silhouette and composition, but should not invent a judgment about acceleration or smoothness between them.

Request a finding in four parts: visible observation, the intended requirement it affects, a possible explanation and a proposed discriminating test. For example, a reviewer might observe that the target merges with the central flare at the peak. The requirement is that contact remains legible. Excessive central opacity is a hypothesis. A useful test removes the central haze while retaining the ring and target pose. This structure turns criticism into a bounded experiment instead of an untraceable rewrite.

Keep a protected list of decisions the reviewer cannot silently change. In this project that includes approved locomotion, established UI direction and the G-only stun/knockdown boundary. A regular move cannot gain a forced hold just because the hold would make the shot easier to compose. Likewise, a reviewer should not replace the character's identity with a generic effect preset merely because that preset produces a cleaner screenshot.

## Compare one meaningful variable
For a proposed Larfleeze command, compare three creature silhouettes while keeping the command timing and path fixed. Ask which creature remains recognizable without color and which overlaps too strongly with Green Lantern's construct vocabulary. Once silhouette is selected, compare only return timing. This sequence separates identity from timing. Changing silhouette, color, motion, camera and duration together makes the winning result difficult to explain and expensive to revise.

Use a short decision log: accepted requirement, rejected variant, observed reason and next unresolved risk. A reviewer disagreement is not a reason to average two vague quality scores. It identifies missing evidence. A front view may settle silhouette; a moving oblique view may settle thickness; continuous playback may settle rhythm. Capture the evidence that addresses the disagreement rather than asking the same broad question repeatedly.

## Finish with a bounded authoring prompt
An effective next prompt can read: create three revisions of the named effect using the same origin, path and lifetime; vary only the width profile; preserve the opponent's silhouette during contact; output the parameters and matched previews; report any unsupported tool feature before substituting it. The exact dimensions belong to the effect brief, not to a universal quality recipe. This is a reusable original prompt pattern, not a command executed in this session.

Promotion should require both an art decision and the later technical checks relevant to the destination. A beautiful render can win the silhouette comparison while still failing cleanup, scale or performance. Keep that limited success. The goal is a review loop that learns which change solved which problem, with enough evidence for another assistant or artist to reproduce the decision after a restart.

## Source record

- [SceneCraft paper abstract](https://arxiv.org/abs/2403.01248) — Generation and visual-feedback research pattern read; not installed or tested.

## Connected production questions

- [AI critique packets that separate observation from edits](../../../03%20VFX/Cinematic%20Atlas/VFX%20and%20AI/AI%20critique%20packets%20that%20separate%20observation%20from%20edits.md) — Provides the underlying observation/diagnosis distinction.
- [Regression galleries and evidence-based promotion](../../../03%20VFX/Cinematic%20Atlas/VFX%20and%20AI/Regression%20galleries%20and%20evidence-based%20promotion.md) — Retains accepted and rejected revisions as evidence.
- [Larfleeze](../../../04%20Characters%20and%20Pop%20Culture/Cinematic%20Atlas/Character%20candidates/Larfleeze.md) — Supplies the specific identity problem used in the comparison.
- [AI Blender scripts as reproducible authoring jobs](AI%20Blender%20scripts%20as%20reproducible%20authoring%20jobs.md) — Turns a review decision into a bounded authoring job.

*Research only. No live application changes, installations, purchases, new effect generation or runtime tests were performed in this authoring-tools pass.*
