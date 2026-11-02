---
title: Rigid — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/constraints/rigid.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/rigid.md
license: CC-BY-4.0 prose; MIT code samples
---

# Rigid

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/rigid.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

A [RigidConstraint](../../reference/engine/classes/RigidConstraint.md) connects two [Attachments](../../reference/engine/classes/Attachment.md) or [Bones](../../reference/engine/classes/Bone.md) and ensures they stay in the same relative position/orientation to each other. This flexibility gives it additional functionality beyond [WeldConstraint](../../reference/engine/classes/WeldConstraint.md), such as attaching accessories to [Attachments](../../reference/engine/classes/Attachment.md) on a character rig.



To attach two [BaseParts](../../reference/engine/classes/BasePart.md) together, versus two [Attachments](../../reference/engine/classes/Attachment.md) or [Bones](../../reference/engine/classes/Bone.md), see [WeldConstraint](weld.md).



When creating a [RigidConstraint](../../reference/engine/classes/RigidConstraint.md) using Studio's [Constraint](../mechanical-constraints.md#create-constraints) button, the tool behaves differently depending on whether you click on existing [BaseParts](../../reference/engine/classes/BasePart.md), [Attachments](../../reference/engine/classes/Attachment.md), or [Bones](../../reference/engine/classes/Bone.md) after the tool is activated:

- Clicking on an existing [BasePart](../../reference/engine/classes/BasePart.md) creates a new [Attachment](../../reference/engine/classes/Attachment.md) upon it as the intended [RigidConstraint.Attachment0](../../reference/engine/classes/RigidConstraint.md) or [RigidConstraint.Attachment1](../../reference/engine/classes/RigidConstraint.md).
- Clicking on an existing [Attachment](../../reference/engine/classes/Attachment.md) or [Bone](../../reference/engine/classes/Bone.md) uses that instance as the intended [RigidConstraint.Attachment0](../../reference/engine/classes/RigidConstraint.md) or [RigidConstraint.Attachment1](../../reference/engine/classes/RigidConstraint.md).

Following the second valid click, a new [RigidConstraint](../../reference/engine/classes/RigidConstraint.md) is created to connect the two new attachments. If either the first or second click is **not** made on a [BasePart](../../reference/engine/classes/BasePart.md), [Attachment](../../reference/engine/classes/Attachment.md), or [Bone](../../reference/engine/classes/Bone.md), the workflow is canceled and no constraint is created.

Related: [Subject index](../../../Indexes/physics.md) · [Reference home](../../../INDEX.md)
