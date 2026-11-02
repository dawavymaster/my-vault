---
title: ControllerSensor — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ControllerSensor.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ControllerSensor.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ControllerSensor

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ControllerSensor.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An abstract base class for [SensorBase](SensorBase.md) types that supply sensory data
to a character controller.


[ControllerSensor](ControllerSensor.md) is an abstract base class for [SensorBase](SensorBase.md)
types whose output is intended to be consumed by a physics-based character
controller such as a [ControllerManager](ControllerManager.md). A [ControllerManager](ControllerManager.md)
reads its [ControllerManager.GroundSensor](ControllerManager.md) and
[ControllerManager.ClimbSensor](ControllerManager.md), both of which are
[ControllerSensors](ControllerSensor.md), to determine how its
[ControllerManager.RootPart](ControllerManager.md) interacts with the world.

[ControllerSensor](ControllerSensor.md) adds no members of its own; it groups the concrete
sensor types that provide controller-relevant data, such as
[ControllerPartSensor](ControllerPartSensor.md), which detects floors and ladders using the same
logic as a [Humanoid](Humanoid.md). Because it is abstract, you don't create a
[ControllerSensor](ControllerSensor.md) directly; use one of its subclasses instead.


**Inherits:** [SensorBase](SensorBase.md)

**Descendants:** [ControllerPartSensor](ControllerPartSensor.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
