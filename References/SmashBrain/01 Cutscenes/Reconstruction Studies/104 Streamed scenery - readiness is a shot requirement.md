---
title: 104 Streamed scenery - readiness is a shot requirement
date: 2026-10-26
tags: [cutscenes, streaming, optimization, scripting, reliability]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 104 Streamed scenery - readiness is a shot requirement

## Official behaviour checked

Roblox's [instance streaming documentation](https://create.roblox.com/docs/workspace/streaming) describes streaming as a Workspace concern, with memory and simulation consequences. Stream-out is not equivalent to destruction. Persistent models are a selective tool, not a reason to retain every asset. Atomic grouping concerns model availability and does not promise that an entire scene has finished loading.

The official [Player definitions](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Player.yaml) say RequestStreamAroundAsync is temporary and cannot guarantee which content arrives; its default timeout is effectively unbounded. AddReplicationFocus and RemoveReplicationFocus are server-side methods. Extra foci have real resource implications. Selected source definitions and hashes are in [primary028](../Records/primary028.json). No engine experiment was performed.

## Original shot-readiness specification

For each shot, list what must exist for the shot to make sense. Separate essential actors and floor support from optional distant decoration. A close conversation may require two actor roots, a table and a wall; an aerial reveal may require an entire skyline silhouette. This list is more useful than a blanket instruction to preload everything. It also gives the director a fallback: if the skyline is unavailable, use a closer shot that preserves the story beat.

The readiness gate should check explicit identifiers and required relationships, not merely wait a fixed number of seconds. A loading request completing does not establish artistic readiness. Confirm the current scene token before and after any asynchronous request. If the user skips while loading, the late callback must not seize control. Coordinate this with study103's ownership contract. Never make the player wait indefinitely because the default timeout was overlooked.

Plan a deadline and an authored fallback. On failure, retain normal gameplay or choose a previously validated close composition. Avoid a cinematic camera flying through empty space while controls are locked. Record the reason the fallback was selected so that a test run distinguishes missing scenery from a missing actor or expired scene token. These are proposed engineering rules, not claims that the current game already implements them.

Current owner decisions still govern map residency: Metropolis stays loaded and other maps follow the approved load/unload policy. This research does not authorize changing that policy. Instead, identify whether an eventual shot crosses a residency boundary and make that dependency explicit. A long-distance camera path can expose scenery that an avatar-centred streaming setup never needed. Camera Focus and replication focus solve different concerns; do not treat a visual focus update as proof that remote geometry is present.

## Measured optimization exercise

Test a warm run, a cold arrival and a constrained-memory run in an authorized environment. Record readiness latency, fallback frequency, visible missing essentials, client memory and frame-time spikes. Measure representative transitions rather than averaging them into a whole-session mean. A rare freeze at the first hero reveal can matter more than a high average frame rate elsewhere.

Release temporary residency support after the scene and verify that repeated runs do not accumulate it. Keep a bounded inventory of retained actors and scene resources. If a large moving assembly causes an expensive transition, consider whether the cinematic actually needs that entire assembly or a smaller authored representation. Any visual substitution must preserve gameplay truth and be clearly separated from authoritative collision and damage.

Prompt: “Use study104 and current map rules. For each cinematic shot, supply required objects, optional detail, readiness deadline, fallback and cleanup ownership. Test cold arrival and interruption during loading. Report actual latency and frame-time evidence. Do not call a streaming request a guarantee, and do not keep the whole world persistent to hide a missing readiness design.”

Related production check: [103 Cutscene ownership - cancellation cannot restore a stale camera](103%20Cutscene%20ownership%20-%20cancellation%20cannot%20restore%20a%20stale%20camera.md).
