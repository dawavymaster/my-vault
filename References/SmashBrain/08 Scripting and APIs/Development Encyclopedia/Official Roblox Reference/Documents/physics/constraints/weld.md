---
title: Weld — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/constraints/weld.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/weld.md
license: CC-BY-4.0 prose; MIT code samples
---

# Weld

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/constraints/weld.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

A [WeldConstraint](../../reference/engine/classes/WeldConstraint.md) connects two [BaseParts](../../reference/engine/classes/BasePart.md) and ensures they stay in the same relative position and orientation to each other. Even if the two parts are not touching, you can weld them together.



To attach two [Attachments](../../reference/engine/classes/Attachment.md) or [Bones](../../reference/engine/classes/Bone.md), versus two [BaseParts](../../reference/engine/classes/BasePart.md), see [RigidConstraint](rigid.md).



Unique to [WeldConstraint](../../reference/engine/classes/WeldConstraint.md) are slight behavioral differences in how Studio handles creation and repositioning of welded parts.





### Weld Creation


When creating a [WeldConstraint](../../reference/engine/classes/WeldConstraint.md) using Studio's [Constraint](../mechanical-constraints.md#create-constraints) button, the tool behaves differently depending on how many [BaseParts](../../reference/engine/classes/BasePart.md) are selected when the tool is activated:

- If no [BaseParts](../../reference/engine/classes/BasePart.md) are selected, the next two [BaseParts](../../reference/engine/classes/BasePart.md) clicked will be connected by a new [WeldConstraint](../../reference/engine/classes/WeldConstraint.md). If the same [BasePart](../../reference/engine/classes/BasePart.md) is clicked twice, no constraint will be created.
- If one [BasePart](../../reference/engine/classes/BasePart.md) is already selected, the next [BasePart](../../reference/engine/classes/BasePart.md) clicked will be connected to the selected one with a new [WeldConstraint](../../reference/engine/classes/WeldConstraint.md).
- If multiple [BaseParts](../../reference/engine/classes/BasePart.md) are selected, those which are touching or overlapping will be automatically welded together by new [WeldConstraints](../../reference/engine/classes/WeldConstraint.md).




### Repositioning Welded Parts


Roblox handles moving a welded part differently depending on whether the part
was moved through its [Position](../../reference/engine/classes/BasePart.md) or through its
[CFrame](../../reference/engine/datatypes/CFrame.md).

- If a welded part's [Position](../../reference/engine/classes/BasePart.md) is updated, that part
  will move but none of the connected parts will move with it. The weld will
  recalculate the offset from the other parts based on the moved part's new
  position.

- If a welded part's [CFrame](../../reference/engine/datatypes/CFrame.md) is updated, that part will move **and**
  all of the connected parts will also move, ensuring they maintain the same
  offset as when the weld was created.

Related: [Subject index](../../../Indexes/physics.md) · [Reference home](../../../INDEX.md)
