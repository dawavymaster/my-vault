---
title: "01 Scene contracts without path coupling"
date: 2026-10-24
tags: [smash, godot-bridge, original-study, engineering]
note_kind: original-bridge-study
implementation_tested: false
---

# 01 Scene contracts without path coupling

**Original SMASH adaptation; proposed exercises are untested.** This study uses selected source reading and does not claim the imported corpus was manually studied.

## Source observation and engine boundary

The Godot scene-organization guide describes reusable sub-scenes becoming fragile when they depend on external node paths. Its examples inject references or connect signals through a parent context. The selected opening sections were read; the entire imported corpus was not. Godot Node paths, scene ownership, and signals do not map directly onto Roblox Instances, replication, or Luau modules.

## Original SMASH exercise

Take one existing ability presentation and identify every assumption it makes about its parent: character model name, attachment location, sound folder, camera owner, and cleanup service. Separate requirements from conveniences. A required hand attachment should have a clear admission error if missing. A cosmetic secondary sound may have a declared fallback. Neither should be discovered through an unbounded recursive name search that accidentally selects another character's object.

Define a small construction contract that receives the accepted actor generation, necessary attachments, effect definition, and lifetime owner. The presentation may report that it reached a cosmetic event, but it must not decide damage or resource awards. Give the caller responsibility for connecting presentation outcomes to the appropriate policy. This makes the effect usable in a preview scene without secretly requiring the entire live match to exist.

Construct two isolated fixtures with different hierarchy names but the same valid attachment contract. The ability should render consistently in both. Then omit one required dependency and verify a precise failure before partial effects are created. Finally, destroy the actor while preparation is pending. A late completion must not attach the effect to a replacement character that happens to reuse the same name.

## What should transfer

The transferable lesson is explicit dependencies and clear ownership. A smaller contract reduces the amount of project history Claude must load to make a safe edit. It also produces better prompts: “This component consumes these five verified inputs” is more actionable than “understand the entire game and make it perfect.” Keep a short evidence packet containing the contract, relevant implementation, one reference clip, and the acceptance fixture.

Do not copy Godot's node lifecycle order into Roblox. Verify the actual initialization and replication sequence, especially when an attachment appears later than the model. Nor should a general decoupling preference become an excuse to replace approved movement modules. BZ1 default locomotion and unchanged flying characters remain preserved; the exercise concerns an ability component's dependencies.

## Acceptance and Claude prompt

A pass demonstrates successful construction in both hierarchies, useful rejection for a missing requirement, and cleanup after actor replacement. It reports separately whether the visual reference was inspected and whether the engine fixture was executed. A clean dependency graph does not prove a convincing R6 pose or cinematic composition.

“Inspect one ability's external dependencies. Replace implicit hierarchy assumptions with a small explicit contract in a proposed design, then build two differently named isolated fixtures. Preserve server authority and current movement. Show the failure message for each missing requirement and identify the exact reference used to judge visual quality.”

Source: [Godot 4.7 reference](../Reference/tutorials/best_practices/scene_organization.md). Review scope: First 7000 source characters: scene dependency problems and injected relationships.

Related: [Bridge index](INDEX.md) · [07 Parallel authoring needs an explicit commit boundary](07%20Parallel%20authoring%20needs%20an%20explicit%20commit%20boundary.md) · [09 Import recipes are part of the asset](09%20Import%20recipes%20are%20part%20of%20the%20asset.md) · [Library index](../INDEX.md).
