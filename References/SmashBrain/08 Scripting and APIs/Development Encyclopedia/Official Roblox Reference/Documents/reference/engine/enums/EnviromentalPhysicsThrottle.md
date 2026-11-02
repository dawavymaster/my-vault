---
title: EnviromentalPhysicsThrottle — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/EnviromentalPhysicsThrottle.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/EnviromentalPhysicsThrottle.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# EnviromentalPhysicsThrottle

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/EnviromentalPhysicsThrottle.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used to control the throttle rate of Roblox's physics engine.


The `EnviromentalPhysicsThrottle` enum is used with
[PhysicsSettings.PhysicsEnvironmentalThrottle](../classes/PhysicsSettings.md), controlling how
aggressively the engine skips physics simulation steps to reduce CPU load.


## Items

### DefaultAuto

Automatically adjusts throttle level based on performance.


**Value:** 0

### Disabled

No throttling; every physics step runs.


**Value:** 1

### Always

Maximum throttling; physics is effectively frozen.


**Value:** 2

### Skip2

Runs 1 out of every 2 steps (50% reduction). If
[Workspace.PhysicsSteppingMethod](../classes/Workspace.md) is set to
[Adaptive](PhysicsSteppingMethod.md), skipping is based on
groups of 4 steps instead of individual steps.


**Value:** 3

### Skip4

Runs 1 out of every 4 steps (75% reduction). If
[Workspace.PhysicsSteppingMethod](../classes/Workspace.md) is set to
[Adaptive](PhysicsSteppingMethod.md), skipping is based on
groups of 4 steps instead of individual steps.


**Value:** 4

### Skip8

Runs 1 out of every 8 steps (87.5% reduction). If
[Workspace.PhysicsSteppingMethod](../classes/Workspace.md) is set to
[Adaptive](PhysicsSteppingMethod.md), skipping is based on
groups of 4 steps instead of individual steps.


**Value:** 5

### Skip16

Runs 1 out of every 16 steps (93.75% reduction). If
[Workspace.PhysicsSteppingMethod](../classes/Workspace.md) is set to
[Adaptive](PhysicsSteppingMethod.md), skipping is based on
groups of 4 steps instead of individual steps.


**Value:** 6

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
