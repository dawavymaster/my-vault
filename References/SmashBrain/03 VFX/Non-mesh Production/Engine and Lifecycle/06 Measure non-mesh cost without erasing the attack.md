---
title: "Measure non-mesh cost without erasing the attack"
date: 2026-10-16
tags: [vfx, non-mesh, performance, quality-tiers, profiling]
status: researched-production-guidance
implementation: false
---

# Measure non-mesh cost without erasing the attack

## Non-mesh is a representation choice, not a performance guarantee

A large translucent particle can cover more pixels than a compact solid object. Many overlapping layers can increase the work needed to produce the final image. Roblox's performance guidance identifies transparency overdraw, particle updates, object density, and draw calls as distinct concerns; it recommends observing the actual workload with profiling tools. [Improve performance](https://create.roblox.com/docs/performance-optimization/improve). The device emulator is useful for layout and controls but is not a substitute for actual device memory measurements. [Design for performance](https://create.roblox.com/docs/performance-optimization/design).

The practical question is what the whole move costs in the intended scene, not whether its asset is called a mesh, beam, or particle. Record camera position, screen resolution, graphics quality, device, number of simultaneous casts, surrounding scene, and whether textures were already loaded. Without those conditions, a reported frame rate is difficult to compare.

## Establish an honest baseline

Capture the scene without the effect, then with a controlled single cast, then with the plausible overlapping workload. Keep the camera path and body animation consistent. Observe the distribution of frame times and the worst relevant intervals rather than only an average FPS value. A short hitch when a texture first appears matters even if the average remains high.

Separate warm playback from first-use behavior. A cached effect can be smooth while an uncached one stalls or displays a fallback. Record both when testing the delivery path. Do not silently preload the entire library to make one benchmark look good; that moves cost into another phase and may increase memory pressure. A future preload policy should select actual near-term dependencies.

Use profiler evidence to choose the next experiment. If transparent rendering dominates, reduce screen coverage, overlap, or unnecessary layers and compare. If script time dominates, inspect repeated property updates, per-frame object discovery, allocation, and lifecycle leaks. If first-use image work dominates, investigate texture size, uniqueness, readiness and loading strategy. These are branches to test, not diagnoses asserted from a screenshot.

## Build quality tiers around meaning

List each layer's responsibility before reducing it. Preserve origin, direction, contact, and recovery visibility before ornamental sparkle. A low tier that removes the only readable hit location while keeping decorative trails has retained the wrong information. The body silhouette and opponent's view should remain comprehensible across all tiers.

Possible reductions include fewer secondary births, smaller occupied screen area, less layered transparency, shorter nonessential residue, a simpler beam edge, or a static shape replacing an expensive animated ornament. Each reduction changes appearance differently. Compare them individually against the artistic brief. Avoid treating a single global multiplier as sufficient for every emitter and every effect family.

Do not impose an arbitrary universal particle budget. A distant spark burst, a full-screen smoke field, and a narrow beam have different costs and perceptual roles. Set a project budget after observing representative devices and match workloads, then revise it with evidence. A beautiful isolated showcase is not the same workload as several combatants using overlapping moves in a dense map.

## Inspect the lower tier as a finished design

Capture low, medium, and high candidates under the same action timing and views. Check for changed apparent range, missing danger cues, a bright fallback rectangle, or residue that hides the next move. If one tier communicates a different attack extent, correct the presentation before calling it an optimization. Visual simplification should not mislead players about the approved gameplay.

Test long enough to reveal accumulation: repeated casts, interrupted effects, and idle periods after combat. Resource counts should return toward the intended baseline. A pool may keep reusable objects by design, so distinguish retained capacity from continuously growing active work. Record the reason for retained objects and whether their callbacks and emission are actually inactive.

Claude prompt: "Profile matched scenes and preserve the test conditions. Identify the expensive stage before changing representation. Reduce ornament while retaining direction, contact and body readability. Compare warm and first-use behavior, simultaneous casts, and repeated-cast cleanup. Do not call the result optimized without measured engine evidence."

This note supplies a measurement plan. No GPU, memory, mobile-device or live-match performance claim is made by this research track, and no UI or locomotion changes are authorized by it.

Related: [Engine and lifecycle index](INDEX.md) · [Particle motion contract](01%20Specify%20particle%20birth%20and%20carrier%20motion%20separately.md) · [Flipbook fallback](04%20Flipbook%20lifetime%20and%20texture%20sampling%20change%20the%20performance.md) · [Lifecycle cleanup](05%20Separate%20effect%20birth%20cancellation%20and%20replay%20authority.md)
