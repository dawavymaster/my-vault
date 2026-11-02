---
title: UIFlexMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/UIFlexMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UIFlexMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UIFlexMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UIFlexMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used with [UIFlexItem.FlexMode](../classes/UIFlexItem.md) to define how the parent
[GuiObject](../classes/GuiObject.md) grows or shrinks.


Used with [UIFlexItem.FlexMode](../classes/UIFlexItem.md) to define how the parent
[GuiObject](../classes/GuiObject.md) grows or shrinks with available space in the container.


## Items

### None

The parent [GuiObject](../classes/GuiObject.md) is unaffected and neither shrinks nor grows.


**Value:** 0

### Grow

Sets an effective `1:0` grow‑shrink ratio on the parent [GuiObject](../classes/GuiObject.md).
Objects set to `Grow` never shrink below their basis size, so overflow may
occur if the container becomes smaller than the flex line's combined basis
size.


**Value:** 1

### Shrink

Sets an effective `0:1` grow‑shrink ratio on the parent [GuiObject](../classes/GuiObject.md).
Objects set to `Shrink` never grow above their basis size, so underflow
may occur if the container becomes larger than the flex line's combined
basis size.


**Value:** 2

### Fill

Sets an effective `1:1` grow‑shrink ratio on the parent [GuiObject](../classes/GuiObject.md).
This setting ensures the flex line always fills the container, even if the
container size changes.


**Value:** 3

### Custom

Enables the [GrowRatio](../classes/UIFlexItem.md) and
[ShrinkRatio](../classes/UIFlexItem.md) properties for the
[UIFlexItem](../classes/UIFlexItem.md), allowing for relative growth or shrinking of the
parent [GuiObject](../classes/GuiObject.md) in a ratio compared to other flex objects also
under control of a [UIFlexItem](../classes/UIFlexItem.md).


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
