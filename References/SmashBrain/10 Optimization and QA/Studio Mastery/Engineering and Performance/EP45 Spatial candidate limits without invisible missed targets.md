---
title: "EP45 Spatial candidate limits without invisible missed targets"
date: 2026-10-25
tags: [smashbrain, engineering, performance, session006]
review_state: primary-source-synthesis-with-bounded-offline-models
---

# EP45 Spatial candidate limits without invisible missed targets

## Narrow source evidence

Roblox distinguishes bounding-box overlap queries from GetPartsInPart's occupied-volume check. A bounds result is a candidate, not necessarily a geometric contact. OverlapParams.MaxParts limits returned parts; zero means no limit. Current documentation also distinguishes IncludeInstances=nil from an empty inclusion list, gives exclusions precedence, and describes collision-group and CanQuery/CanCollide filtering. [WorldRoot](https://create.roblox.com/docs/reference/engine/classes/WorldRoot), [OverlapParams](https://create.roblox.com/docs/reference/engine/datatypes/OverlapParams).

## Original failure scenario

An area ability requests up to twenty overlapping parts, then removes scenery and deduplicates the remaining parts into characters. A dense decorative object contributes many candidate parts. The target the player expects to hit never reaches the post-filter stage. The profiler shows fewer returned entries, but the apparent optimization has made gameplay depend on decoration density.

This is not solved by sorting the truncated list afterward. Sorting cannot recover a candidate that was never returned. Nor should the implementation assume the returned order is nearest-first unless its chosen API explicitly guarantees that ordering. Establish the eligible population before limiting the result where the supported filter contract permits it. If the ability means the nearest three characters, query or maintain a suitable character candidate set, deduplicate it, evaluate the relevant distance and visibility rules, then apply the character-level selection.

One character can have multiple eligible parts. Therefore a part count is not a target count. Record both. A fifteen-part result containing one character and a three-part result containing three characters have very different gameplay meaning. Retain the link between a query result and the authoritative character identity instead of assuming the first ancestor named Model is the combat actor.

## A falsifiable fixture design

Construct a disposable query scene with one legal target, a hollow decorative shell whose bounds overlap the attack, several irrelevant colliders, an excluded attacker and a target with multiple body parts. Keep two captures: the broad candidate set and the final eligible actor set. Vary only the decorative density, then vary the MaxParts policy. A valid optimization must preserve the selected legal actors under the declared ability rules.

An executed offline selector demonstrates the cap failure with a declared input order: four ineligible decorative records followed by one legal target. A cap of four before filtering loses the target; filtering the complete set and selecting by the declared actor metric preserves it. Additional tests cover repeated body parts, deterministic distance ties and inconsistent per-actor distances. This is a consumer-policy counterexample, not an emulation or observation of engine query ordering.

This session did not execute that scene in Studio. The fixture is an actionable future test, not a measured result. The offline contact witness in EP44 provides a distinct ideal-geometry counterexample; it does not emulate Roblox's broad phase, filtering or ordering. Keeping those evidence boundaries separate prevents a passing Python test from falsely approving an engine query configuration.

## Reusable filters without shared mutation races

Current docs allow reusable OverlapParams objects. Reuse can avoid repeated construction, but a mutable object shared between independent ability jobs needs clear ownership. If one job changes an exclusion list while another expects its own filter, a later query can silently use the wrong population. Prefer a stable per-policy configuration or a scoped owner that prepares all fields before the synchronous query. Do not make one global mutable filter a hidden communication channel between abilities.

The modern inclusion fields are a source-discovered option, not proof that every installed Studio/runtime build supports them. Inspect the actual target build before a migration. Document the existing compatible route when necessary. Do not mix new and legacy filter semantics without a deliberate test that establishes which fields govern the result. The empty-list versus nil distinction deserves a specific case because a refactor that replaces missing data with an empty array can change inclusion from everything to nothing.

## Cost and correctness measurements

Measure query count, candidate part count, unique actor count, narrow-phase work and final selected actor count. Keep category definitions identical between baseline and candidate. A smaller candidate list is a useful intermediate observation, but only real timing captures can establish the cost improvement. A lower total duration obtained by omitting legal targets fails the quality contract.

For a bounded attack, compare a broad query followed by meaningful filtering against a more precise query under realistic scene density. Keep the same geometry, eligible actors, attack path and authoritative frame. Do not enable brute-force diagnostic settings as a production optimization. If the intended target population is naturally small, an explicit actor registry might simplify completeness, but its lifecycle and streaming assumptions must then be tested rather than hidden.

## Claude task prompt

Inspect one area ability's full selection path. State whether limits apply to parts, actors or selected hits. Show where filtering and deduplication occur. Prepare a decoration-density negative control, an empty inclusion list case, a multi-part actor and an excluded self. Report completeness before performance. Keep a proposed filter migration separate from gameplay tuning and verify its target-build compatibility in an isolated scene before any live change.

Related: [EP44 Swept contacts and the initial overlap blind spot](EP44%20Swept%20contacts%20and%20the%20initial%20overlap%20blind%20spot.md), [EP43 Cost admission before expensive combat work](EP43%20Cost%20admission%20before%20expensive%20combat%20work.md), [EP09 Streaming return without duplicate subscriptions](EP09%20Streaming%20return%20without%20duplicate%20subscriptions.md), [Delivery and contact witness guide](Tools/Delivery%20and%20contact%20witness%20guide.md), [INDEX](INDEX.md)
