---
title: "Parameter search with fixed cameras and controlled variants"
tags: [research, vfx, ai-authoring]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Parameter search with fixed cameras and controlled variants

**Source basis:** PromptVFX explores generated hypotheses and visual feedback. Its research workflow motivates controlled comparisons, without proving that a quality score certifies gameplay. [PromptVFX paper, version 2](https://arxiv.org/html/2506.01091v2)

Automated variation can accelerate effect design if the comparison isolates a meaningful decision. Choose a small parameter family such as core width, branch density or recoil amplitude, and hold camera, timing, background and seed constant. Generate a bounded set of candidates whose differences are easy to explain. The goal is to answer a production question, not to produce the largest possible grid of attractive images. A broad random search often obscures the relationship between cause and result.

Begin with a baseline and define the acceptance criteria before seeing variants. For example, a burst may need a clear source direction, a visible target silhouette and an ending that no longer implies danger. Record which criteria are hard constraints and which are aesthetic preferences. Use representative cameras rather than only the angle most flattering to the effect. Include at least one difficult background and an overlap case where another power competes for attention. These are proposed design experiments, not executed runtime benchmarks.

The failure is selecting a variant because it scores well on a single peak image while its motion or cancellation is worse. Another is using a model-generated quality score as if it were a human playtest or a performance measurement. Keep separate dimensions for prompt fit, visible structure, temporal coherence and unresolved gameplay questions. If every candidate fails an essential criterion, revise the construction rather than choosing the least bad one and declaring success. Preserve the baseline for later comparison even when a promising candidate is found.

For validation, compare candidates in randomized order and inspect short clips as well as matched frames. Ask reviewers to explain their preference with visible evidence. Then rerun the selected parameter choice using several documented seeds and additional cameras to check robustness. Stop expanding the search when new variants no longer answer a new question. The output should be a chosen revision, a concise rationale and the cases it still fails. This makes AI iteration systematic without implying that more generations, longer prompts or more elaborate scoring automatically create a production-quality effect.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Stable point identity for deterministic variation](Stable%20point%20identity%20for%20deterministic%20variation.md) · [AI critique packets that separate observation from edits](AI%20critique%20packets%20that%20separate%20observation%20from%20edits.md) · [Regression galleries and evidence-based promotion](Regression%20galleries%20and%20evidence-based%20promotion.md) · [Existing study: Concurrent effects and palette collision](../../Development%20Studies/VFX%20production/Concurrent%20effects%20and%20palette%20collision.md)
