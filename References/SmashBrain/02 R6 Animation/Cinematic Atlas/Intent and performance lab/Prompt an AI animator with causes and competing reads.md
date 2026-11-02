---
title: "Prompt an AI animator with causes and competing reads"
tags: [research, cinematography, animation, ai, production]
date: 2026-10-16
evidence: original-experiment-and-production-guidance
implementation_tested: offline-only
---

# Prompt an AI animator with causes and competing reads

A useful animation brief gives the assistant a reason for each important change and a way to discover that the result communicates something else. Start with the physical event, character intention, visible stimulus, camera and permitted interaction state. Then name the two or three readings most likely to compete with the intended one. For the cautious reach, those competing readings are a slow reach, a mechanically delayed arm and a deliberate second attempt. A direction such as more emotion supplies no comparable test.

An original brief for this exercise is: keep the same performer, prop, initial pose and camera; show the character initially considering contact, withdrawing before committing, then choosing to touch. Make the withdrawal visible in silhouette. Preserve the feet as an explicit geometric constraint, and report whether that constraint produces an awkward body pose. Do not add a prop response unless it is part of the declared event. Supply the authored curves, saved scene and selected-frame evidence with the result.

The assistant should first propose the causal beats in ordinary language. For example, attention turns toward the prop, the hand approaches, commitment weakens, the hand withdraws, and a later decision restarts the reach. Only then should it assign tentative frames. Frame numbers are adjustable production choices rather than a proof that the order is meaningful. In the actual A2 revision, one reach value changed while the other curves stayed fixed, creating an inspectable response to a specific ambiguity.

Ask the assistant to distinguish three evidence classes in its handoff. Authoring checks establish what values were generated. Saved-artifact checks establish whether those values survive reload and evaluation. Visual observations establish what can actually be seen in the inspected images. An intention label belongs to none of those classes by itself. A numerical assertion can prove a hand stayed0.10 units from a plane; it cannot prove that an audience understood fear.

A strong review prompt is: describe the physical event before reading the author's intention; identify any hand reversal, body commitment and attention change; list at least one plausible alternative interpretation; then propose the smallest revision that would make the intended event clearer. This campaign did not run a statistically blinded viewer study. The labels A, B and C keep image captions concise, but the producing and reviewing assistants may know the intended categories. Do not present that workflow as measured recognition accuracy.

Require failure preservation. If a generated pose satisfies contact but hides the secondary arm, keep the render and record the occlusion. If a dense bake produces a brief rotation failure, retain the exact time and artifact rather than replacing the record with a cleaner summary. These negative examples make future prompts more precise because they connect an apparently reasonable instruction to an observed weakness.

For SMASH production, add the character's approved visual identity, camera restrictions, control-denial rules and delivery context. The assistant should retrieve those constraints from current project notes instead of assuming a generic action game. Ask it to return a short implementation boundary: offline study, imported rig test, isolated Studio test or verified live behavior. The present exercise reaches the first category only. It demonstrates an AI-assisted authoring and review process, not trained model weights or a finished animation system.

## Evidence

[Original experiment](Artifacts/experiment.json) · [Controlled hesitation revision](Artifacts/revision.json) · [Reproduction files](Artifacts/README.md)

## Related production notes

[Direct three intentions before polishing the same reach](Direct%20three%20intentions%20before%20polishing%20the%20same%20reach.md) · [Contact validity does not prove an interaction performance](Contact%20validity%20does%20not%20prove%20an%20interaction%20performance.md) · [Lab index](INDEX.md)
