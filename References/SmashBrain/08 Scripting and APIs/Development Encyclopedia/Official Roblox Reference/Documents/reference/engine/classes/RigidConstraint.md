---
title: RigidConstraint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/RigidConstraint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RigidConstraint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RigidConstraint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RigidConstraint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Creates a rigid connection between two [Attachments](Attachment.md) or
[Bones](Bone.md).


**RigidConstraint** connects two [Attachments](Attachment.md) or
[Bones](Bone.md) and ensures they stay in the same relative
position/orientation to each other. This flexibility gives it additional
functionality beyond [WeldConstraint](WeldConstraint.md), such as attaching accessories to
[Attachments](Attachment.md) on a character rig.

The fastest way to create this constraint is by selecting
**Rigid&nbsp;Constraint** through Studio's **Create** menu in the toolbar's
**Model** tab.

Note that this tool behaves differently depending on whether you click on
existing [BaseParts](BasePart.md), [Attachments](Attachment.md), or
[Bones](Bone.md) after the tool is activated:

- Clicking on an existing [BasePart](BasePart.md) creates a new [Attachment](Attachment.md)
  upon it as the intended [RigidConstraint.Attachment0](RigidConstraint.md) or
  [RigidConstraint.Attachment1](RigidConstraint.md).
- Clicking on an existing [Attachment](Attachment.md) or [Bone](Bone.md) uses that
  instance as the intended [RigidConstraint.Attachment0](RigidConstraint.md) or
  [RigidConstraint.Attachment1](RigidConstraint.md).

Following the second valid click, a new [RigidConstraint](RigidConstraint.md) is created to
connect the two new attachments. If either the first or second click is
**not** made on a [BasePart](BasePart.md), [Attachment](Attachment.md), or [Bone](Bone.md), the
workflow is canceled and no constraint is created.


**Inherits:** [Constraint](Constraint.md)

**Memory Category:** BaseParts

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
