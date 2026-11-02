---
title: A material review prompt that requires counterexamples
tags: [prompt, modeling, materials, evaluation, efficiency]
date: 2026-10-25
---
# A material review prompt that requires counterexamples

## Why this prompt exists

A request to make a model professional is too broad to diagnose a bad finish. The new [five-render Blender witness](MaterialLab006/comparison.jpg) provides a specific counterexample: identical geometry can look different because a data image receives different interpretation. The earlier [depth experiment](Lab/README.md) provides the complementary failure: a perfect front silhouette can conceal incorrect depth. A useful reviewer must distinguish both. This prompt is original guidance grounded in those saved experiments; it is not evidence that Claude has already passed an evaluation.

The goal is a small working packet that retrieves the relevant material studies, rather than loading the whole vault. More notes help only when the current decision can find them. Do not claim that reading thousands of pages or issuing a long instruction changes model weights or guarantees professional skill. The evidence comes from the produced artifact and review process.

## Reusable instruction

Act as the material and reference-accuracy reviewer for this physical game asset. Read the current owner rules, the asset brief, the selected reference views and the relevant material diagnostics. Preserve the approved R6 body and locomotion. Use the current tool assignments; do not redesign hair, UI or gameplay while reviewing a surface.

Begin by separating visible reference facts from inferred hidden structure and artistic choices. Identify the required silhouette, large material regions, scale of texture detail and intended camera distances. Record uncertainty when the reference does not reveal a surface. Do not invent a precise hidden dimension because the brief asks for accuracy.

Review geometry under a neutral material before judging final shading. Then compare the same camera and lighting with the normal input disconnected, a declared neutral normal texture, and the authored normal texture. For a roughness mismatch, inspect the image's data interpretation and compare a constant roughness control before changing the light or sculpting the surface. Preserve before and after captures, actual settings and source hashes.

Choose the largest visible defect and explain its likely cause. Make one bounded correction, render the same views, and report which defect improved and which did not. Do not score your own work as perfect. The acceptance report must include at least one failure case that would have fooled a weaker review, such as a matching front view with wrong side depth or a different highlight caused by the texture interpretation rather than the shape.

End with the selected asset revision, evidence paths, unresolved destination questions and the next smallest useful test. Separate source-render correctness, export correctness, destination import correctness and runtime cost. A file on disk proves only that the file exists; each stronger claim needs its own observation.

## How to evaluate the response

Give the reviewer the depth pair without telling it which candidate is wrong. Ask whether the front view alone is sufficient. It should request or inspect the side comparison before approving volume. Then give the neutral-normal triplet with identical geometry metadata. It should investigate interpretation and material wiring rather than prescribe extra bevels as the first response. These are proposed blinded exercises; no Claude run was performed here.

The reviewer should preserve disagreement when evidence is incomplete. For example, the current Roblox texture page's conflicting resolution statements should be reported as a documentation issue, not resolved by confidence. A useful output can be short: finding, evidence, correction and limitation. Verbosity does not compensate for an untested claim.

## Usage and boundaries

Retrieve this note together with the asset-specific reference and only the diagnostic matching the observed failure. Add the UV handoff study when normal orientation is suspect, and the texture allocation study when detail disappears at the intended view. Avoid repeating the complete campaign in every prompt. That is a practical way to reduce avoidable context usage while retaining a concrete standard of review, although no token-cost or quality equivalence benchmark has yet been run.

Related: [Depth ambiguity](01%20A%20perfect%20front%20silhouette%20can%20hide%20a%20broken%20model.md), [Neutral map test](07%20Neutral%20normal%20maps%20can%20become%20false%20surface%20direction.md), [Texture evidence](10%20Texture%20resolution%20needs%20a%20visible%20purpose%20and%20a%20verified%20limit.md), [Packet basics](06%20A%20reference-accuracy%20packet%20Claude%20can%20actually%20use.md).
