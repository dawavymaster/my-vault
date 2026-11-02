---
title: "02 Data layout is a measured choice"
date: 2026-10-24
tags: [smash, godot-bridge, original-study, engineering]
note_kind: original-bridge-study
implementation_tested: false
---

# 02 Data layout is a measured choice

**Original SMASH adaptation; proposed exercises are untested.** This study uses selected source reading and does not claim the imported corpus was manually studied.

## Source observation and caution

The Godot data-preferences article compares arrays, dictionaries, and objects, and its source explicitly marks it outdated. That flag is preserved in the imported note. Its engine-specific storage descriptions are not promises about Luau tables. Some informal complexity language also needs care: copying an array still depends on the amount of data copied, even when an explanation counts the copy as one operation.

## Original SMASH exercise

Consider an active-effect registry queried in three ways: iterate every active effect, find one action's effect by identity, and remove finished effects. Begin by measuring the actual size and cadence. A registry with twenty entries and infrequent lookup has a different design problem from tens of thousands of entries queried every frame. Avoid importing a sophisticated storage pattern merely because a reference engine uses it internally.

Compare a simple list, an identity map, and a deliberately maintained pair of structures in an isolated Luau fixture. State the invariants for the paired version: every live identity appears once, every list entry has a matching map record, and removal updates both consistently. The speed advantage of a second index must justify its maintenance and failure surface.

Build workloads with steady creation, burst creation, cancellation, repeated removal, and long quiet periods. Include identity reuse with a new generation. Measure operation cost and retained memory, but also assert that no dead effect is returned and no live effect is lost. An implementation that skips expensive correctness work is not an equivalent faster candidate.

## Engine differences

Godot's Variant containers, typed packed arrays, resource references, and engine ownership have different behavior from Roblox Instances and Luau table garbage collection. A literal translation of a GDScript container choice may erase the advantage being studied. Use official Luau guidance and the actual profiler for the target implementation after identifying the abstract access pattern here.

Keep algorithmic scale distinct from constant overhead. A linear scan can be appropriate for a tiny bounded set. A hash lookup can still involve allocation, resizing, and poor locality. “Constant time” does not mean zero cost, and an average-case claim is not a worst-case guarantee. The review should name the maximum intended workload and behavior when that bound is exceeded.

## Claude efficiency and acceptance

Give Claude a compact workload specification, the registry contract, and measured baseline. It should propose one change at a time and explain which query benefits. Do not ask it to refactor every collection in the game. This reduces usage by narrowing retrieval and avoids a broad rewrite that introduces invisible state inconsistency.

A pass includes an independent semantic oracle, measured workload results, and a decision that may retain the simpler structure. Include the upstream outdated warning in any implementation brief so future readers do not turn a historical engine explanation into current authority.

“Identify the actual access pattern and workload bound before choosing data structures. Compare a simple baseline with one alternative, test identity reuse and repeated removal, and account for index-maintenance complexity. Do not transfer Godot container internals to Luau by name alone. Report whether the measured gain warrants the additional invariants.”

Source: [Godot 4.7 reference](../Reference/tutorials/best_practices/data_preferences.md). Review scope: First 6500 source characters: arrays, dictionaries, complexity discussion; upstream explicitly marks the article outdated.

Related: [Bridge index](INDEX.md) · [07 Parallel authoring needs an explicit commit boundary](07%20Parallel%20authoring%20needs%20an%20explicit%20commit%20boundary.md) · [12 Optimization begins with the players bad moment](12%20Optimization%20begins%20with%20the%20players%20bad%20moment.md) · [Library index](../INDEX.md).
