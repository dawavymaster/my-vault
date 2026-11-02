---
title: "07 Parallel authoring needs an explicit commit boundary"
date: 2026-10-24
tags: [smash, godot-bridge, original-study, engineering]
note_kind: original-bridge-study
implementation_tested: false
---

# 07 Parallel authoring needs an explicit commit boundary

**Original SMASH adaptation; proposed exercises are untested.** This study uses selected source reading and does not claim the imported corpus was manually studied.

## Source observation and engine boundary

Godot's thread-safety guide distinguishes safe server operations from unsafe active-scene manipulation and warns about concurrent mutation of shared resources. These are version-specific Godot rules, not permission to call equivalent-looking Roblox or Blender operations from arbitrary threads. The transferable question is who owns the live state and when a computed result may be committed.

## Original SMASH exercise

Consider an AI helper that analyzes reference images while another operation prepares a model export. Independent analysis may run concurrently, but applying both results to the same live Blender scene needs coordination. Each proposed result should identify the scene revision, object identity, source reference, and expected prior state. A result generated from an old scene must not overwrite a newer manual correction silently.

Create a fake queue with two model-analysis results. Complete them in reverse order, rename a target object, replace it with another object using the same name, and modify a vertex or transform between analysis and commit. The commit policy should distinguish a harmless display rename from an incompatible state change. A stale result can be rejected or recomputed; it should not be applied to whatever object currently matches the name.

For Roblox parallel work, inspect the current thread-safety tags of every engine API used and retain a serial authority boundary. For Blender, use the supported execution context and avoid simultaneous scene mutation from separate helpers. This note does not authorize tool installation or concurrent live-editor execution. It describes a safe design for later isolated tooling.

## Data and evidence ownership

Treat reference images, exported files, and review receipts as separate artifacts. An analysis of yesterday's render does not approve today's mesh. Bind results to hashes or other appropriate immutable identities and include the coordinate frame and camera setup for geometric comparisons. A result with no source identity is advice, not verification.

Keep worker output compact and typed enough to validate. A worker can return proposed measurements and reasons; the owner decides whether those results still apply. This reduces repeated model context because each helper receives a bounded problem, but it does not make unverified findings authoritative. A well-structured mistaken answer still needs a test or visual review.

## Acceptance and Claude prompt

A pass rejects stale and replaced-object results, permits independent valid work, bounds retries, and preserves the user's newer edits. It records which API constraints were actually checked. Performance benefit must be measured separately from correctness; launching more workers is not automatically faster or more reliable.

“Identify the immutable inputs, worker output, and sole commit owner for this tool. Rehearse reversed completion, object replacement, and a manual edit during analysis. Bind review evidence to the exact scene and export. Keep live Blender mutation sequential and verify Roblox parallel API safety before proposing a worker implementation.”

Source: [Godot 4.7 reference](../Reference/tutorials/performance/thread_safe_apis.md). Review scope: Full source page read: scene tree, rendering, physics, navigation, containers, and resource restrictions.

Related: [Bridge index](INDEX.md) · [01 Scene contracts without path coupling](01%20Scene%20contracts%20without%20path%20coupling.md) · [13 Reproducible source differs from generated cache](13%20Reproducible%20source%20differs%20from%20generated%20cache.md) · [Library index](../INDEX.md).
