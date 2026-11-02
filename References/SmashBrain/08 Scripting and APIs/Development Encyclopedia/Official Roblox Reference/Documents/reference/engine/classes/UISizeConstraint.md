---
title: UISizeConstraint — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/UISizeConstraint.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UISizeConstraint.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UISizeConstraint

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UISizeConstraint.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Ensures a [GuiObject](GuiObject.md) does not become larger or smaller than the
constraint's maximum size or minimum size.


The [UISizeConstraint](UISizeConstraint.md) ensures a [GuiObject](GuiObject.md) does not become
larger or smaller than the [MaxSize](UISizeConstraint.md) and
[MinSize](UISizeConstraint.md). For example, if
[MaxSize](UISizeConstraint.md) is set to

`(200, 200)`
 and
[MinSize](UISizeConstraint.md) to 
`(100, 100)`
, the constrained object cannot scale to be
larger than 200&times;200 pixels or smaller than 100&times;100 pixels.

Note that if the object with this constraint is also under the control of a
[UILayout](UILayout.md) such as [UIGridLayout](UIGridLayout.md), the **constraint** determines
the object's minimum/maximum size and overwrites any size the layout would
apply.


**Inherits:** [UIConstraint](UIConstraint.md)

**Memory Category:** Instances

## Properties

### UISizeConstraint.MaxSize

The largest size, in pixels, the parent object is allowed to be.


The largest size, in pixels, the parent object is allowed to be. The **X**
and **Y** of this value must be greater than or equal to the corresponding
components of [MinSize](UISizeConstraint.md).


**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### UISizeConstraint.MinSize

The smallest size, in pixels, the object is allowed to be.


The smallest size, in pixels, the object is allowed to be. The **X** and
**Y** of this value must be less than or equal to the corresponding
components of [MaxSize](UISizeConstraint.md).


**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#uisizeconstraint) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
