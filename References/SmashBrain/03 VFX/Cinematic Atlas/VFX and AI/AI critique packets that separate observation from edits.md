---
title: "AI critique packets that separate observation from edits"
tags: [research, vfx, ai-authoring]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# AI critique packets that separate observation from edits

**Source basis:** PromptVFX reports iterative visual feedback for functions animating existing 3D Gaussians. Applying that review principle to Roblox requires a separate implementation and evidence. [PromptVFX paper, version 2](https://arxiv.org/html/2506.01091v2)

The paper’s stated limitations include no physical contact/collision and no creation of new smoke or fire particles beyond the existing Gaussians. This constrains the analogy: a review loop can be studied without claiming a ready-made Roblox effects generator.

An AI reviewer is more useful when it receives controlled evidence and a precise question than when it is asked whether an effect looks amazing. Build a critique packet containing the brief, artifact revision, camera definitions, phase labels and a small set of comparable captures. Ask the reviewer to identify visible failures before proposing edits. Each finding should point to a frame or interval and explain which intended message became unclear. Unsupported claims about unseen runtime behavior should be excluded.

Separate observation, diagnosis and correction. An observation might be that the target silhouette disappears during the release frame. A diagnosis could be excessive overlapping opacity near the center. A proposed correction might reduce one layer or move its mass outward. These are different confidence levels. Preserve the distinction so the next generator does not treat a speculative cause as established fact. PromptVFX offers a research example of visual feedback in iterative generation, but its reported Gaussian-scene workflow is not a validated Roblox authoring tool.

The failure is a reviewer that rewards brightness and complexity because the prompt asks for greater spectacle without a clarity constraint. Another is a feedback loop that changes several parameters at once and cannot explain why the result improved. Use a bounded edit request with the protected visual invariants repeated. Reject suggestions that alter approved movement, UI or combat outcomes to make the effect easier to stage. A visually persuasive correction still needs its cost and lifecycle examined separately.

For a proposed evaluation, give the same packet to an independent reviewer without the generator's preferred explanation. Compare the locations and severity of their findings. Where they disagree, produce a targeted new capture or controlled variant rather than averaging vague scores. Keep failed candidates and their rejection reasons in the gallery. Automated image scores can help sort large batches, but they cannot establish counterplay, asset rights or multiplayer correctness. The useful loop is evidence, diagnosis, one deliberate change and renewed evidence, with a clear record of what was actually viewed and what remains an inference.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Reference evidence cards before effect reconstruction](Reference%20evidence%20cards%20before%20effect%20reconstruction.md) · [Parameter search with fixed cameras and controlled variants](Parameter%20search%20with%20fixed%20cameras%20and%20controlled%20variants.md) · [Regression galleries and evidence-based promotion](Regression%20galleries%20and%20evidence-based%20promotion.md) · [Existing study: An effect review matrix that finds different failures](../../Development%20Studies/VFX%20production/An%20effect%20review%20matrix%20that%20finds%20different%20failures.md)
