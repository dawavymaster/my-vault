---
title: 116 Cutscene cost sheet - image complexity and retained memory
date: 2026-10-26
tags: [cutscenes, optimization, profiling, memory, testing]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 116 Cutscene cost sheet - image complexity and retained memory

## Narrow primary facts

Roblox's [performance guidance](https://create.roblox.com/docs/performance-optimization/improve) identifies transparency overdraw and batching limitations as rendering concerns, and warns that duplicated asset identities can interfere with instancing. It also distinguishes work that needs frame-frequency updates from work better triggered by events. These are general engine considerations, not measurements of the references in this batch.

The official [Scene Analysis guide](https://create.roblox.com/docs/performance-optimization/scene-analysis) describes inspecting client and server scene composition during tests. Script memory concerns Luau allocations rather than all texture or sound asset memory. An unparented instance can still be referenced; its presence alone does not prove a leak. Animation memory and retained instances deserve separate inspection. These facts motivate the original workflow below; no Studio performance test was run here.

## Original per-shot cost sheet

Associate every expensive shot with its visual purpose. A sheet should record shot ID, duration, active actors, animation tracks, visible transparent layers, unique texture/material identities, dynamic lights, camera update responsibilities and cleanup owner. Keep actual measurements in distinct columns from estimates. A predicted high-cost shot is a profiling candidate, not a measured failure. A low particle count is likewise not proof that a large full-screen transparent field is cheap.

Use the city battle in study114 as an exercise. Separate persistent environment cost from the temporary explosion and from group animation. Capture a baseline with the environment alone, then actors, then effects, then the intended final combination. Keep camera, viewport, graphics setting and scene state consistent enough for comparison. Record frame-time distributions and visible artifacts, not only an average FPS. Report the device, duration and warm-up state so another person can reproduce the result.

For the bright rush in study113, test whether an effect that is short but covers most of the screen creates a spike. Compare a reduced-layer version that retains the directional rays and central accent. The artistic question is whether the event still reads; the engineering question is whether the measured cost improves under the same conditions. Neither is answered by declaring the effect “optimized” after reducing a number in a configuration file.

## Lifetime belongs to direction

Specify when the cutscene acquires and releases its camera, tracks, effects, prop attachments, sounds and connections. A cancelled sequence must not leave the camera update running or a sound attached to a vanished actor. A replay should not accumulate old tracks. Finish and cancel are different paths that need separate checks. If an effect is pooled, state who resets it before the next use and which references intentionally remain alive.

Use Scene Analysis to investigate an observed growth pattern. Compare before, after one run, after repeated runs and after the planned cleanup interval. Keep intentional caches separate from unexplained retention. Do not equate destroying a parent with demonstrating that every script reference and connection has disappeared. Conversely, do not label every retained object a leak when a documented reuse pool owns it.

## Practical acceptance evidence

An original test matrix should include a normal completion, skip, actor removal, death during the shot, repeated activation and a low-effects setting. Where streaming applies, test the arrival and loss of required scenery with an explicit fallback. Preserve the owner's current map-loading policy rather than silently changing it for the test. This research grants no authorization to alter the live game.

A successful report pairs each measured change with the visual result. If lowering transparency layers improves cost but destroys the attack direction, that is an unfinished tradeoff. If a frame-time improvement exists only in an empty editor scene, report that limit. Avoid universal claims such as one emitter always equalling one draw call; render paths and scene conditions require current evidence.

Prompt: “Use study116 with the current target-device budget. Provide before/after measurements, matching camera conditions and a reduced-effects visual comparison. Check cutscene resource ownership on completion and cancellation. Separate Luau memory, animation memory and rendered asset cost. Do not claim game optimization from an offline render or a note.”

Related: [110 R6 twitch diagnosis - authored snaps versus animation blending](110%20R6%20twitch%20diagnosis%20-%20authored%20snaps%20versus%20animation%20blending.md) for animation blending and [112 Spectator truth - contact and powers must agree across views](112%20Spectator%20truth%20-%20contact%20and%20powers%20must%20agree%20across%20views.md) for consistent multiplayer outcomes.
