---
title: A reference-accuracy packet Claude can actually use
tags: [prompt, modeling, reference, evaluation, efficiency]
date: 2026-10-25
---
# A reference-accuracy packet Claude can actually use

## Purpose

This original workflow turns an instruction such as “make it accurate” into a small, reviewable contract. It builds on the campaign's actual Blender depth experiment and the existing production toolkit. It does not train Claude's weights, guarantee expert output, or prove that a connected Blender session can execute every step. The packet reduces avoidable ambiguity and provides evidence for correction.

The first packet should be short enough to reread before each revision. Use a character or prop identifier, the current owner constraints, a small set of selected reference views, a list of visible features, the intended use, and the acceptance cameras. Link broader research rather than loading thousands of unrelated notes into the same instruction. Retrieval should narrow the current question; quantity is useful only when the relevant evidence can be found.

## Divide observations from decisions

For each reference, write what is visible separately from what is inferred. “The front view has a broad rectangular head above a narrow handle” is an observation. “Its hidden depth is equal to its width” is an unsupported inference unless another source establishes it. A faithful model may still require an original choice for unseen areas. Label that choice and keep it easy to revise.

State which reference wins when sources conflict. A film close-up, a comic illustration and a stylized game model may all describe the same character while disagreeing on proportions. Mixing them without a hierarchy produces a hybrid that matches none of them. The hierarchy can be local: one source for the main silhouette, another for a small mechanism that the first source never shows. Record that exception instead of silently changing the target halfway through the build.

Separate camera uncertainty from geometry uncertainty. Require the comparison camera to be saved before a geometry correction. If a camera change is necessary, show its effect on an unchanged object. This prevents the agent from repeatedly improving the screenshot through reframing while the model's structure remains wrong. The [camera study](02%20Match%20camera%20assumptions%20before%20changing%20proportions.md) supplies a detailed diagnostic order.

## A concrete execution instruction

Read the selected reference packet and relevant owner rules. Produce a coarse shape model first. Render the declared front, side and three-quarter views with fixed cameras and neutral material. List the three largest deviations using image locations or named contours, not adjectives such as “off” or “AI-looking.” Correct one structural cause at a time and preserve before/after views. Once structure passes review, add materials and physical detail in separate passes. Finish with the intended gameplay-distance view and a pose or attachment check. Save the source, hashes, settings and unresolved assumptions. Never report a pipeline step as tested solely because a file exists.

The corresponding reviewer should receive the target, candidate and declared constraints without the author's self-score. Ask it to identify a wrong silhouette, a camera confound, a missing feature, a material mismatch and a likely use-case failure. A reviewer that only praises detail is not performing the assigned inspection. If it cannot see a required view, it should request that view within the working process rather than invent a hidden surface.

## Make failure cheap to diagnose

Use counterexamples in evaluation. The [lab](Lab/README.md) contains a candidate whose front mask matches perfectly while side depth is wrong. Any evaluator that approves this candidate from front overlap alone fails the test. A second useful proposed counterexample is a detailed prop with the wrong grip pivot. A third is a correct silhouette rendered with a material that hides its edge under the game's lighting. These test different failure categories and should not be averaged into one flattering number.

Stop revising when the declared checks pass and remaining differences are documented. Do not continue adding microdetail merely to consume time or grow the vault. Conversely, do not call an unfinished shape accurate because a texture makes it look expensive. The packet should make both forms of waste visible. Efficient work means preserving evidence and changing the cause of a failure, not compressing every stage into an unverified final render.

Related: [Modeling track](INDEX.md), [Import contract](04%20Import%20pivots%20are%20part%20of%20the%20model%20contract.md), [Rigid R6 costume review](05%20Rigid%20R6%20costume%20detail%20without%20silhouette%20debt.md), [Visual evidence track](../../../01%20Cutscenes/Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/INDEX.md)
