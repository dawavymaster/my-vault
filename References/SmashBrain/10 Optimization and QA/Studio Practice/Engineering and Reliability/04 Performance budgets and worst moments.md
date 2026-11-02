---
title: "Performance budgets and worst moments"
tags: [studio-practice, engineering, reliability, original-synthesis]
date: 2026-10-24
status: researched-production-guidance
implementation: false
---

# Performance budgets and worst moments

## Evidence and scope

Brent Randall's **VALORANT's 128-Tick Servers** (Riot Games, 2020-08-31) describes dividing performance work into measured subsystems and checking production-like conditions. It also gives examples where previously beneficial hardware choices stopped being beneficial after the workload changed. Roblox creators cannot assume access to Riot's operating-system controls or server tick configuration. [Primary article](https://www.riotgames.com/en/news/valorants-128-tick-servers).

Review mode: article performance-budget sections and production-environment conclusion read. No SMASH profiler capture collected. All budgets and scenarios below are proposals to measure, not benchmark results.

## Original SMASH adaptation: budget the moment players actually experience

The useful performance question is not whether an empty arena runs smoothly. It is whether the game remains readable and responsive during its expensive legitimate moments: several ultimates overlapping, a respawn, new assets arriving, UI feedback, and spectators looking toward the same combat area. Build a scene matrix that deliberately combines those demands without pretending every feature always reaches its maximum simultaneously.

Separate client render cost, client script cost, server decision cost, physics cost, network traffic, and memory retention. A faster server script cannot remove GPU overdraw from a full-screen transparent effect. A lower particle count may not repair a repeated expensive spatial query. Record where a capture was taken and what device or simulation it represents. A desktop Studio window is not evidence for the weakest supported phone.

Assign provisional budgets from an observed baseline and a target device tier. Label them as provisional until measured. For example, a 60-fps presentation target implies approximately 16.7 milliseconds per presented frame, but it does not grant every subsystem that entire amount or prove a server tick budget. Keep headroom for variability. Report median, slow-tail distribution, and the longest stalls with their event context; an average can conceal a visible hitch on every respawn.

## Concrete decision: preserve the telegraph while reducing optional expense

Suppose an ultimate contains a core danger boundary, an attacker silhouette, several ornamental shock rings, drifting sparks, camera shake, and background debris. If the frame fails its target, identify the dominant expense. Propose a quality ladder that preserves the danger boundary and the essential motion silhouette while scaling optional layers. Do not shorten the actual threat window as a graphics optimization, and do not remove the only cue that tells the opponent where the attack will land.

For imported Blender models, distinguish triangle count from total scene expense. Material splits, texture residency, transparency, collision representation, and repeated unique exports can matter as much as a headline polygon count. Compare the imported result with the source model using the same camera and lighting where possible. A performance simplification needs evidence that the silhouette or contact surfaces still satisfy the reference, not merely a smaller file.

Measure before and after under the same scenario and record the artifact identities. If an optimization changes both geometry and lighting, the comparison cannot isolate which change helped. Prefer one meaningful variable per experiment unless the change is intentionally a bundled production decision, in which case state that limitation.

## Failure signatures

A periodic hitch suggests recurring work or a growing queue. A one-time first-use hitch suggests initialization or loading. A cost that grows with total session history suggests retained objects or unbounded collections. A cost that grows only with visible screen coverage suggests rendering pressure. A cost that grows with actor pairs suggests a potentially quadratic interaction path. These are diagnostic hypotheses, not conclusions without a trace.

## Acceptance checks and Claude handoff

Keep a reproducible stress scene with a fixed action schedule and a record of device, quality tier, resolution, active actors, and warm/cold loading state. Verify that the important contact and danger cues remain visible in the reduced tier. Repeat only enough to distinguish normal variation from the expected change, and retain a representative capture plus summary instead of dumping every frame into the vault.

Ask Claude: “Identify the largest measured contributor, propose the smallest change, predict the specific metric that should improve, and state which visual or gameplay promise could regress.” Require the same scenario afterward. Reject claims such as optimized, mobile-ready, or AAA solely because a script was shortened. Performance is a property of the observed workload and environment.

Related: [Load scenarios](09%20Scenario%20load%20tests%20and%20trustworthy%20gates.md) · [Resource lifetimes](05%20Resource%20leases%20and%20stale%20callbacks.md) · [Build identity](10%20Blender%20artifact%20identity%20and%20review%20gates.md) · [Index](INDEX.md).
