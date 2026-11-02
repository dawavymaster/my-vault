---
title: AutomaticSize — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AutomaticSize.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AutomaticSize.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AutomaticSize

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AutomaticSize.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

UI objects with [AutomaticSize](../classes/GuiObject.md) enabled will
increase in size up to maximum size allowed by the parent (if there is one)
and no smaller than the [Size](../classes/GuiObject.md) property bounds.


UI objects with [AutomaticSize](../classes/GuiObject.md) enabled will
increase in size up to maximum size allowed by the parent (if there is one)
and no smaller than the [Size](../classes/GuiObject.md) property bounds. To enable
[AutomaticSize](AutomaticSize.md), set the value to an enum value other than `None`.

This enum is used by [GuiObject.AutomaticSize](../classes/GuiObject.md) and
[ScrollingFrame.AutomaticCanvasSize](../classes/ScrollingFrame.md) to determine whether and how
resizing occurs based on child content.

For more information, see
[Automatic Sizing](../../../ui/size-modifiers.md#automatic-sizing).


## Items

### None

Default sizing behavior.


**Value:** 0

### X

Automatically resize element along the **X** axis to fit child contents.


**Value:** 1

### Y

Automatically resize element along the **Y** axis to fit child contents.
Text objects will only resize along the **Y** axis if their `TextWrapped`
property is enabled.


**Value:** 2

### XY

Automatically resize element along the **X** and **Y** axes to fit child
contents.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
