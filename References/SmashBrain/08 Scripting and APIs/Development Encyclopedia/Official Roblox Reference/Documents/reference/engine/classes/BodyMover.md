---
title: BodyMover — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BodyMover.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyMover.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BodyMover

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyMover.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Base class for objects that continually exert forces to assemblies.


`BodyMover` is the abstract base class for the set of legacy objects that
exert forces to assemblies in different ways. In general, the subclasses of
`BodyMover` are:

- [BodyForce](BodyForce.md) exerts a force relative to world coordinates.
- [BodyPosition](BodyPosition.md) exerts force to maintain a certain world position.
- [BodyVelocity](BodyVelocity.md) exerts force to maintain a certain velocity.
- [BodyThrust](BodyThrust.md) exerts a force relative to object coordinates which
  applies torque if positioned in a certain way.
- [BodyGyro](BodyGyro.md) exerts torque to maintain a certain orientation.
- [BodyAngularVelocity](BodyAngularVelocity.md) exerts torque to maintain a certain angular
  velocity.
- [RocketPropulsion](RocketPropulsion.md) exerts both translational and rotational forces to
  cause an assembly to track down another.


**Inherits:** [Instance](Instance.md)

**Descendants:** [BodyAngularVelocity](BodyAngularVelocity.md), [BodyForce](BodyForce.md), [BodyGyro](BodyGyro.md), [BodyPosition](BodyPosition.md), [BodyThrust](BodyThrust.md), [BodyVelocity](BodyVelocity.md), [RocketPropulsion](RocketPropulsion.md)

**Tags:** ["NotCreatable", "Deprecated"]

**Deprecation Message:** This class has been deprecated. See the
[mover constraints](../../../physics/mover-constraints.md) article for an
overview of `Class.BodyMover` replacements, as well as the
[legacy conversion notes](../../../physics/mover-constraints.md#legacy-mover-conversion).


**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
