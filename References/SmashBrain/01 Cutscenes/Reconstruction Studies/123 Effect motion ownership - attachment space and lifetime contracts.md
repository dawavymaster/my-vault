---
title: 123 Effect motion ownership - attachment space and lifetime contracts
date: 2026-10-26
tags: [cutscenes, VFX, nonmesh, lifecycle, optimization, API]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 123 Effect motion ownership - attachment space and lifetime contracts

## Verified engine distinctions

The official [ParticleEmitter definition](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ParticleEmitter.yaml) was read and its selected definitions recorded with a source hash in [primary031](../Records/primary031.json). Disabling emission stops new particles; existing particles expire naturally, while Clear removes them. LockedToPart makes active particles follow their parent. VelocityInheritance concerns inherited velocity at emission. OneShot flipbooks use Lifetime to distribute frames and ignore FlipbookFramerate; other flipbook framerates have a documented maximum of 30. LightEmission changes blending and does not illuminate the environment.

The official [Beam definition](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Beam.yaml) describes a two-dimensional projection in three-dimensional space. FaceCamera affects its orientation to the camera. Curve controls use attachments, and Segments controls straight subdivisions. Color or transparency sequences with n keypoints require at least n−1 segments to show those transitions. These are API facts; they do not identify the implementation of any downloaded reference. No engine experiment was run in this session.

## Original ownership model for authored effects

Treat every visible effect layer as having a contract with four fields: coordinate space, time source, lifetime and cleanup owner. A fifth field names its visual purpose. For example, a sword-leading line could follow a weapon attachment, use scene time, exist during one sweep and be owned by the scene effect controller. A released ember cloud could be born from sampled positions, remain in world space, expire after its own lifetime and be owned by a pooled effect instance. This is a design schema for future implementation, not an installed Forge interface.

The contract prevents a common visual contradiction. A character changes direction after a slash, but the supposed residue turns with the character because it is still attached. The opposite error occurs when a charge that should stay on a hand is emitted once into world space and the hand moves away. Both can look like weak animation even though the body track is correct. Diagnose the coordinate-space mismatch before adding more keys to the performer.

Separate scene time from wall-clock time. A directed scene may pause, seek backward, skip forward or restart. An effect authored only as an irreversible burst can look correct once and fail on the second preview. Define what seeking to the middle means: reset and simulate from a known point, reconstruct a deterministic state, or explicitly state that the preview is approximate. Do not call a seekable preview exact unless the implementation demonstrates matching states.

For a one-shot fire texture, choose the desired visible lifetime before selecting atlas content. A sequence that must progress with particle age should not depend on an ignored control. Keep the main slash silhouette and residual fragments on separate lifetimes when they have different storytelling jobs. A very bright leading line may last briefly while a darker outline gives the eye longer to understand the arc. This is an artistic proposal supported by the visible phases in [120 Outlined fire sword - shape hierarchy before particle density](120%20Outlined%20fire%20sword%20-%20shape%20hierarchy%20before%20particle%20density.md); the reference's emitter settings are unknown.

## Multi-view depth and cinematic cheats

A nonmesh effect can occupy meaningful spatial depth without being a volumetric object. Several layers can have different positions, paths and occlusion relationships. Nevertheless, a single thin element may become weak from an edge view. Determine the actual camera envelope: one authored cinematic camera, multiple spectator cameras, or unrestricted gameplay. Test the views the product requires rather than promising all-angle volume from one flattering screenshot.

Use a witness camera to detect whether the apparent arc crosses the actor, floats away from its intended origin or collapses to a line. If a controlled cinematic uses a camera-oriented layer, record that dependence in the shot sheet. If the effect must survive arbitrary views, redesign its spatial arrangement and reassess cost. More overlapping transparent layers can solve one silhouette problem while increasing another performance problem; measure the finished choice on target conditions.

## Lifecycle and evaluation exercise

Build a small isolated test scene only when implementation is requested. Give it start, stop-emitting, cancel, seek and restart actions. A successful cancel should follow a declared policy: graceful expiration for optional residue, immediate removal for a scene that no longer owns the view, or another explicit design choice. Keep hit detection independent of the cosmetic layer's lifetime. An expired visual must not silently cancel authoritative damage, and a lingering visual must not repeatedly apply it.

Evaluate five cases: actor turns during residue, actor disappears, scene restarts immediately, camera changes sides, and reduced-effects mode is selected. Capture the initial and final active-instance counts and the time until all owned resources are released. Compare actual measurements with the budget; do not infer optimization from fewer mesh objects alone. No measurements have been made here.

Prompt: “Retrieve study123 before writing nonmesh effect code. Supply a per-layer contract for coordinate space, scene time, lifetime and cleanup. Distinguish emission stop from particle removal and confirm the selected flipbook mode's timing behavior from the API. Test turn, cancel, restart and camera-side changes in an isolated requested implementation. Report verified results, approximate preview behavior and remaining failures separately.”

Pair with [116 Cutscene cost sheet - image complexity and retained memory](116%20Cutscene%20cost%20sheet%20-%20image%20complexity%20and%20retained%20memory.md) for shot cost and [124 Eclipse and Forge - a shared event sheet without competing clocks](124%20Eclipse%20and%20Forge%20-%20a%20shared%20event%20sheet%20without%20competing%20clocks.md) for the authoring-tool handoff.
