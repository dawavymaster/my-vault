---
title: "Profiling cinematic spectacle as a repeatable experiment"
tags: [research, deep-archive, performance, vfx, animation]
date: 2026-10-14
status: research-and-proposed-exercises
implementation: false
---
# Profiling cinematic spectacle as a repeatable experiment

## Evidence reviewed

Peter McNeill's [RDC 2024 performance talk](https://www.youtube.com/watch?v=cWDNVvOh4o0) was sampled through automatic captions at 05:17–07:10 and 09:56–11:40. He distinguishes visible triangle workload from draw-call overhead and cautions against treating geometry count as the only rendering concern. His numeric examples are presentation examples, not universal SMASH budgets. Roblox's [performance overview](https://create.roblox.com/docs/performance-optimization) separates frame rate, memory, and join time and recommends an identify–improve–monitor cycle. The [improvement guide](https://create.roblox.com/docs/performance-optimization/improve) also discusses avatar changes and animation workloads. No profiling session was run for this archive.

The first task is to make the expensive moment reproducible. Choose a specific camera, set of characters, ability sequence, and map location. A large explosion viewed from outside its radius may cost very differently from the same effect filling the screen. A crowded roster preview may stress a different part of the system than a fight. Record those conditions before comparing results. Otherwise a change in camera direction or nearby players can make an optimization appear successful even when the underlying cost has not improved.

## Proposed experiment ladder

Capture a baseline with the scene's ordinary movement and no ultimate active. Then add one ultimate, two overlapping ultimates, and the expected worst plausible combination. Keep the camera route and participants consistent. Measure the same intervals rather than reporting only a single average number. A brief stall at the moment an asset first appears can feel worse than a slightly slower but stable sequence. Record frame-time behavior, memory before and after repeated use, and any delay before the effect becomes visible. These observations answer different questions and should not be collapsed into one performance score.

Separate the effect into meaningful layers for diagnosis: character animation, opaque geometry, transparent effects, lighting, camera/post effects, audio, and temporary object management. Disable one layer at a time in a research copy to discover which change produces a meaningful difference. This is not a recommendation to ship the stripped version. It is a way to identify the cause before deciding how to preserve the intended image at lower cost. Removing half the particles is an arbitrary response if the actual stall comes from loading a large asset or rebuilding a character hierarchy.

Quality should be judged from the player's view. A tiny distant object may not need the same detail as the hero's close-up hand, while a simple translucent layer can still cover a large screen area. Preserve the features that communicate the action: the projectile's leading shape, the target boundary, the impact direction, and the character silhouette. Reduce detail that is invisible or redundant first. A lower-cost effect can look stronger if it has a clearer hierarchy, but that is a hypothesis to compare visually, not a guarantee that fewer elements are always better.

## Repetition and lifecycle

Run the sequence repeatedly and inspect what remains after it ends. Temporary models, connections, trails, and sounds need a defined lifetime. A single successful activation does not expose accumulation. Also test interruption: if the caster disappears, the target respawns, or a cinematic is cancelled, the cleanup path should still restore a stable scene. The memory record should be interpreted with awareness of caching rather than assuming every retained byte is a leak. The useful question is whether repeated use reaches a reasonable steady state or continues to grow without a justified owner.

Performance and visual correctness can interact. Aggressively reducing animation updates may make a distant character acceptable but harm a close-up grapple. Pooling an effect may save creation cost while leaving stale attachments or colors if reset behavior is incomplete. A more detailed model may improve a silhouette but increase loading pressure on a low-memory device. Record those tradeoffs in the review rather than calling a change simply optimized. The proposal should state the visual feature preserved, the measured bottleneck addressed, and the cases that still need testing.

The final research artifact should be a compact table of scene conditions, measurements, and images from equivalent moments. Avoid collecting many screenshots that differ only cosmetically. One baseline, one diagnosis, and one validated improvement are more useful than a long chronological gallery. This study is a plan for later authorized implementation and testing. It does not change the game's quality settings, remove effects, or establish a fixed triangle or draw-call ceiling. The intended outcome is a repeatable way to keep dramatic ultimates smooth while preserving the specific visual ideas that make them worth rendering.

Related: [Animation and production curriculum](Animation%20and%20production%20curriculum%20INDEX.md) · [Media candidate records](../Records/animation_media_candidates.json).
