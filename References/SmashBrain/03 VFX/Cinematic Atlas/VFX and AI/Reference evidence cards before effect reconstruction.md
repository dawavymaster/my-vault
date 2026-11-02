---
title: "Reference evidence cards before effect reconstruction"
tags: [research, vfx, ai-authoring]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Reference evidence cards before effect reconstruction

**Source basis:** VFX Creator studies reference- and text-controlled video effects. A reference image or generated video still does not reveal the original runtime construction. [VFX Creator paper, version 4](https://arxiv.org/html/2502.05979v4)

An AI assistant can describe an impressive reference confidently while misunderstanding its depth, timing or construction. Begin reconstruction with an evidence card that records what was actually inspected. A still image supports shape, color and composition observations; sampled frames support limited changes between timestamps; continuous playback supports stronger timing judgments. None of these alone reveals the original particle count, shader graph or production technique. Keep those implementation hypotheses separate from visible evidence.

The card should identify the source, relevant character version, viewed interval, camera movement and unresolved questions. Annotate a few stable landmarks: where the effect begins, which contour dominates, how its center moves and what remains after the peak. State uncertainties explicitly, such as whether a bright edge is geometry, a sprite or a lighting artifact. This prevents the next assistant from treating a plausible guess as a recovered production fact. Use the card to choose an experiment that distinguishes representations rather than demanding a literal copy immediately.

The failure case is a generated effect based on a cropped preview that omits the cancellation or recovery phase. It may match the peak image yet feel wrong in motion. Another is a reference whose camera movement is mistaken for particle travel. Compare landmarks against the environment where possible, and mark camera-relative estimates as estimates. If the reference is unavailable, the card can preserve metadata and a research question, but it must not be counted as a viewed study or a completed visual analysis.

For the proposed workflow, the AI returns the evidence card first, then a layer hypothesis with confidence labels and a short list of required views. A reviewer checks whether every construction decision can be traced to an observation, an approved rule or a clearly identified original proposal. The resulting artifact is useful even before any effect is built because it exposes missing information. It also avoids treating a polished generated image as a valid runtime target without knowing how the effect should behave from the defender's view or after interruption.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Constraint briefs an effect generator can execute](Constraint%20briefs%20an%20effect%20generator%20can%20execute.md) · [Generated concepts versus approved runtime textures](Generated%20concepts%20versus%20approved%20runtime%20textures.md) · [AI critique packets that separate observation from edits](AI%20critique%20packets%20that%20separate%20observation%20from%20edits.md) · [Existing study: An effect review matrix that finds different failures](../../Development%20Studies/VFX%20production/An%20effect%20review%20matrix%20that%20finds%20different%20failures.md)
