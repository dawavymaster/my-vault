---
title: "EP39 Cache signatures need dependency-specific negative controls"
date: 2026-10-25
tags: [smashbrain, engineering, eclipse, blender, optimization]
review_state: original-study-with-isolated-source-function-execution
---

# EP39 Cache signatures need dependency-specific negative controls

## Actual signature omission and positive control

The source-function witness created an animated camera and computed the companion’s digest. It then changed the camera’s static lens value. Evaluated vertical FOV changed from approximately 22.89519338 to 15.37689612 degrees, but the digest stayed identical. A separate positive control changed output width and caused the digest to change.

The [digest body](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/engine.py) fingerprints selected animation and scene settings. This is not a cryptographic collision demonstration. The measured difference was outside the fields represented by that signature. A stronger hash algorithm would not fix an omitted dependency.

The experiment did not run live synchronization, poll transport or a manual export. Those paths may evaluate or send fresh state separately. Therefore the result does not prove that every lens edit is stale in the installed plugin. It proves that this particular digest is insufficient as a universal identity for evaluated camera output.

## Original optimization lesson

Caching is useful only when its invalidation contract matches its purpose. A key designed to detect curve edits can be appropriate for that narrow task and inappropriate for deciding whether a final rendered camera is unchanged. Give each signature a name that states what it covers. Avoid calling a selective curve fingerprint a complete asset identity.

For an ability authoring tool, list the dependencies of the result being cached. A sampled body pose may depend on an action, parent transform, constraint target and rig definition. A camera image additionally depends on projection, output aspect and other settings. A VFX preview may depend on source textures, emitter parameters, attachments and phase. Hashing only one convenient file or object does not automatically cover those dependencies.

Use negative controls that change one meaningful input while keeping the others fixed. If the output changes and the signature does not, either expand the signature or document a separate invalidation path. Use a positive control to show that the detector is active. This session’s lens and output-width pair does exactly that without requiring a full live editor integration.

## Balancing cost and correctness

Do not respond by hashing an entire game or traversing every object on each frame. That can make an optimization more expensive than the work it avoids. Separate cheap continuous checks from explicit expensive validation at export or commit boundaries. A live preview may tolerate a narrow signal if a manual final export performs a complete reevaluation. That contract must be tested rather than assumed.

Version the signature schema. If the dependency set changes, old cache entries must not masquerade as new ones merely because the same hash field exists. Record which source settings and asset identities produced a cached take. A content hash proves identity of the bytes hashed; it does not prove that the selected bytes describe the entire required state.

Keep correctness and performance measurements separate. This experiment detects an omission. It does not measure the cost of a broader digest or show that a proposed replacement is faster. Benchmark a bounded candidate under representative editing operations after its correctness cases are defined. Preserve the artist’s motion and visual intent while testing the cache behavior.

## Failure signatures and acceptance

Watch for previews that update only after an unrelated edit, exports whose metadata claims freshness despite a changed evaluated result, and invalidation routines that depend on undocumented manual steps. Each can have several causes. A controlled dependency test is more useful than repeatedly restarting the editor and assuming the issue disappeared.

Acceptance needs a dependency matrix: meaningful changes that must invalidate, irrelevant changes that should not, and explicit refresh operations that bypass the cache. Include static lens, animated lens, output aspect, parent changes and curve edits only when they affect the specific cached product. Do not claim the current witness exercised all these cases; only static lens and output width were measured.

## Claude task prompt

Before optimizing authoring with a cache or digest, state the exact product and dependency contract. Build one output-changing negative control and one detected positive control. Explain omissions as dependency coverage, not hash weakness. Verify any alternate refresh path before claiming stale output is impossible. Keep performance claims separate from correctness results and preserve current source art while testing invalidation.

Evidence: [Companion witness guide](Tools/Eclipse%20producer%20witness%20guide.md), [executed receipt](Tools/BridgeEvidence/session005-v2/results.json), [source ledger](Records/session005-sources.json).

Related: [EP10 First playable readiness beyond preload completion](EP10%20First%20playable%20readiness%20beyond%20preload%20completion.md), [EP25 Pool caps and memory evidence without false leaks](EP25%20Pool%20caps%20and%20memory%20evidence%20without%20false%20leaks.md), [EP35 The Eclipse companion take is not a glTF export](EP35%20The%20Eclipse%20companion%20take%20is%20not%20a%20glTF%20export.md), [Batch index](INDEX.md).
