---
title: "Per-participant asset readiness outcome ledgers"
date: 2026-10-24
tags: ["smash", "engineering", "applied-study", "studio-practice", "asset-readiness"]
status: research-study
implementation_tested: false
---

# Per-participant asset readiness outcome ledgers

## Production failure

A cutscene's preload call returns and the loading UI declares success. One required animation failed, a texture pack was never a supported preload target, and a late-joining participant has a different local asset state. The camera moves to an empty composition. The bug is a false claim about readiness, not simply an insufficiently long delay.

This exercise designs evidence for readiness without changing the live loading screen, streaming settings, or current repair work. It asks what was requested, what outcome was observed, which participant observed it, and which shot depends on it. Any implementation belongs to the authorized loading task after comparison with current code.

## Source evidence

The [ContentProvider PreloadAsync documentation](https://create.roblox.com/docs/reference/engine/classes/ContentProvider) says individual fetch failures do not make the method itself error and that a callback reports final status per asset. It identifies SurfaceAppearance and MaterialVariant as unsupported preload targets and notes that invisible textures may later leave memory. A returned call is therefore narrower evidence than “everything required is visibly ready.”

## Original SMASH adaptation

Maintain a requested dependency ledger for each participant and sequence revision. Entries identify the semantic dependency, platform content reference, requested operation, observed status, observation time, and whether the dependency is mandatory for the next transition. Distinguish discovered, requested, fetch succeeded, fetch failed, unsupported, timed out by policy, and visibly verified. These states are not interchangeable.

Avoid a single percentage over arbitrary descendants. A thousand optional decorative textures can dominate the count while one missing camera rig or animation blocks the shot. Group requirements by the decision they enable: first controllable frame, next shot, required combat representation, or optional embellishment. Weighting is a product decision, not a reason to mislabel failed assets as complete.

Use a readiness token tied to the participant, sequence revision, and current scene generation. A reply from an earlier scene cannot satisfy a new barrier. Likewise, one player's successful fetch is not evidence about another player's client. The server may coordinate a policy, but it cannot directly observe every local rendered result merely by receiving a message saying “ready.”

## Concrete diagnostic exercise

Create a fake dependency set with one valid asset, one invalid reference, one unsupported preload target, one optional decoration, and a dependency introduced after the initial set was collected. Feed synthetic status events into a ledger. Expected behavior is an honest mixed outcome with a specific unresolved blocker, not a general success because the method returned.

Then reorder and duplicate callbacks. The ledger must converge without double-counting. Include an old generation's late success after the new scene begins and verify that it cannot clear the current blocker. Record the reason a dependency was excluded from the initial set; an unobserved asset is not automatically an optional asset.

A policy deadline should produce a named policy outcome. It may allow a deliberately composed fallback, keep a participant in a safe state, or cancel the sequence according to the game's requirements. It must not simply relabel every outstanding entry as successful. This note does not choose the live loading policy or bypass any current requirement to load before play.

## Visual readiness and quality

Separate content fetch from scene presence and scene composition. A downloaded mesh can still be absent because its instance was not replicated, its parent was not ready, or the camera targets the wrong revision. A correctly loaded animation can still have the wrong rig mapping. A picture of the shot can expose these failures, but the picture must be associated with the exact client and sequence state.

For expensive sequences, make the minimal required shot understandable even when optional dust or small ambient effects are absent. This is an authoring resilience goal, not permission to downgrade the requested art silently. Record which optional substitutions occurred so a visual reviewer does not approve a fallback thinking it is the complete effect.

## Acceptance and adversarial checks

Test disconnect during preparation, a new participant arriving after a barrier was formed, a dependency list changing during a tool rebuild, and a local success followed by later eviction or object destruction. Define which events require rechecking and which retain sufficient evidence. Avoid endless polling of every asset when a clear generation change can invalidate the relevant subset.

A pass is an accurate outcome ledger with no false success under the synthetic cases, plus a documented distinction between fetched content and observed rendering. It does not certify runtime behavior until the corresponding isolated engine tests are performed.

## Claude task prompt

“Inspect the current loading contract without changing it. Build a diagnostic ledger for one sequence and distinguish individual fetch outcomes, unsupported targets, scene presence, and visible readiness. Simulate stale and duplicated callbacks. Report blockers honestly and leave loading-screen or streaming policy changes to the authorized live task.”

Related: [Spatial disagreement](10%20Server%20and%20client%20spatial%20query%20disagreement.md) · [Late-join recovery](18%20Late-join%20snapshots%20with%20a%20gap%20recovery%20path.md) · [Index](INDEX.md).
