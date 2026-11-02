---
title: "10 Asset validation that protects artistic intent"
tags: ["smash", "graphics-production", "claude-execution"]
date: 2026-10-24
type: original-production-study
---

# 10 Asset validation that protects artistic intent

**Evidence status:** Original production synthesis. Linked primary passages inform the distinction being discussed; proposed tests were not executed. No live game, model, animation, profiler or audio changes are claimed.

Primary references: [Binary Data Storage](../glTF/Binary%20Data%20Storage.md), [Geometry](../glTF/Geometry.md), [JSON Encoding](../glTF/JSON%20Encoding.md).

The glTF references define structural relationships among buffers, accessors, attributes and JSON data. These checks can catch malformed assets, but structural validity and visual correctness remain different questions. A perfectly valid export can still face backward, lose a grip relationship or flatten the intended material hierarchy.

Build two acceptance layers. The structural layer checks required data, references, dimensions and supported features. The artistic layer checks silhouette, proportions, contact, hierarchy, material meaning and animation behavior. Keep both results visible. Do not report a validator pass as proof that a character resembles the reference.

Use a manifest to record the intended deliverables and their dependencies. A missing texture should be detectable before someone opens a large scene. A renamed material should not silently redirect another object's appearance. Preserve exact export settings and version information so a successful result can be reproduced.

For an arena set, separate collision intent from rendering geometry. A correct visible doorway is not enough if its physical proxy blocks traversal. Conversely, collision correctness does not excuse a silhouette that hides an opening from the player. Use a small representative route containing a doorway, corner, slope and repeated module before approving the entire set.

When a test fails, report the expected relationship, the observed relationship and the smallest reproducible asset. Avoid dumping the entire world into an opaque debugging request. A targeted example reduces Claude's context use while preserving the evidence needed to diagnose the problem.

Acceptance requires named structural checks and an actual visual review at intended camera distances. Include failures and unresolved importer differences rather than silently discarding them. This research batch converted references and checked its own files; it did not run an asset validator on a game deliverable. Claude must maintain that distinction when using these notes to plan future work.

Related: [01 Export contracts before visual polish](01%20Export%20contracts%20before%20visual%20polish.md), [03 Tangent space seams and mirrored surfaces](03%20Tangent%20space%20seams%20and%20mirrored%20surfaces.md), [12 Reference retrieval without imaginary APIs](12%20Reference%20retrieval%20without%20imaginary%20APIs.md), [Study index](INDEX.md).
