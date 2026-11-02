---
title: UIAspectRatioConstraint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/UIAspectRatioConstraint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIAspectRatioConstraint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UIAspectRatioConstraint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIAspectRatioConstraint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Ensures the parent UI element maintains a particular aspect ratio.


The [UIAspectRatioConstraint](UIAspectRatioConstraint.md) enforces a **width‑to‑height** aspect
ratio on a [GuiObject](GuiObject.md) regardless of its core size, even if that size is
set as a percentage of its parent. For example, inserting this constraint as a
child of a [Frame](Frame.md) and setting the constraint's
[AspectRatio](UIAspectRatioConstraint.md) property to `2`
(`2:1`) keeps the frame's width at twice that of its height. Similarly,
setting this constraint's
[AspectRatio](UIAspectRatioConstraint.md) property to `0.5`
(`0.5:1`) keeps the frame's width at half that of its height.

Setting this constraint's
[AspectRatio](UIAspectRatioConstraint.md) to the default of `1`
(`1:1`) is a convenient way to prevent non‑proportional scaling/stretching of
an [ImageLabel](ImageLabel.md) with a square image asset.

Note that when a UI object is under control of both a layout structure such as
[UIListLayout](UIListLayout.md) and a [UIAspectRatioConstraint](UIAspectRatioConstraint.md), the constraint
will **override** the layout and control the object's size.


**Inherits:** [UIConstraint](UIConstraint.md)

**Memory Category:** Instances

## Properties

### UIAspectRatioConstraint.AspectRatio

Determines the width-to-height ratio to maintain.


This property determines the width‑to‑height ratio to maintain. To flip
the ratio to height‑to‑width, take the inverse (divide `1` by the number
or raise to the -1st power). This value must be greater than `0`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIAspectRatioConstraint.AspectType

Determines how the maximum size of the object is limited.


This property determines how the maximum size of the object is limited.

- When set to [FitWithinMaxSize](../enums/AspectType.md), the
  object will be the maximum size possible within its own
  [AbsoluteSize](GuiBase2d.md).

- When set to [ScaleWithParentSize](../enums/AspectType.md),
  the object's maximum size will be the size of the parent while still
  maintaining the aspect ratio.


**Type:** AspectType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UIAspectRatioConstraint.DominantAxis

Determines the axis to use when setting the new size of the object.


This property determines which axis to use when setting the new size of
the object, assuming it would otherwise exceed the size of the parent.


**Type:** DominantAxis

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#uiaspectratioconstraint) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
