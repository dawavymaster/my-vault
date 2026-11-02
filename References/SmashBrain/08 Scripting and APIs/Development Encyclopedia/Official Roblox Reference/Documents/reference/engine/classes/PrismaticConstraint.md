---
title: PrismaticConstraint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PrismaticConstraint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PrismaticConstraint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PrismaticConstraint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PrismaticConstraint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Constraint which creates a rigid joint between two
[Attachments](Attachment.md), allowing them to slide along one axis but not
rotate.


A **PrismaticConstraint** creates a rigid joint between two
[Attachments](Attachment.md), allowing them to slide along one axis but not
rotate. This constrains the attachments so that their **X** axes are collinear
but pointing in opposite directions. It also constrains the attachments so
that their **Y** axes are parallel.

This constraint inherits many properties from [SlidingBallConstraint](SlidingBallConstraint.md)
including [ActuatorType](SlidingBallConstraint.md),
[LimitsEnabled](SlidingBallConstraint.md),
[Velocity](SlidingBallConstraint.md), and more. Please refer to
[SlidingBallConstraint](SlidingBallConstraint.md) for details on configuring a
[PrismaticConstraint](PrismaticConstraint.md).

When configuring this constraint, it may be helpful to study
[Roblox Units](../../../physics/units.md) to understand how Roblox units
compare to metric units.


**Inherits:** [SlidingBallConstraint](SlidingBallConstraint.md)

**Memory Category:** BaseParts

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
