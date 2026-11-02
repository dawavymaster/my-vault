---
title: RibbonTool — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/RibbonTool.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RibbonTool.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RibbonTool

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RibbonTool.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Identifies a Studio ribbon toolbar tool, used with
[Plugin:GetSelectedRibbonTool()](../classes/Plugin.md) and [Plugin:SelectRibbonTool()](../classes/Plugin.md).


[RibbonTool](RibbonTool.md) represents the set of built-in tools available on the Roblox
Studio ribbon toolbar. Values from this enum are returned by
[Plugin:GetSelectedRibbonTool()](../classes/Plugin.md) to identify which tool is currently
active, and passed to [Plugin:SelectRibbonTool()](../classes/Plugin.md) to programmatically
activate a tool from a plugin script.


## Items

### Select

The **Select** tool, which selects objects in the viewport.


**Value:** 0

### Scale

The **Scale** tool, which resizes selected parts along their axes.


**Value:** 1

### Rotate

The **Rotate** tool, which rotates selected parts around the three primary
axes.


**Value:** 2

### Move

The **Move** tool, which translates selected parts along the three primary
axes.


**Value:** 3

### Transform

The **Transform** tool, which provides combined move, scale, and rotate
handles in a single gizmo.


**Value:** 4

### ColorPicker

The **Color** tool, which opens the color picker to paint the color of
selected parts.


**Value:** 5

### MaterialPicker

Deprecated ribbon **Color**/**Material** picker tool; use **Material
Manager** instead.


**Value:** 6

**Deprecation Message:** Deprecated in favor of Material Manager. Don't use.


### Group

The **Group** tool, which groups the selected objects into a
[Model](../classes/Model.md).


**Value:** 7

### Ungroup

The **Ungroup** tool, which dissolves a selected Model and promotes its
children to the parent container.


**Value:** 8

### None

Represents no ribbon tool being active.


**Value:** 9

### PivotEditor

The **Edit Pivot** tool, which repositions the pivot point of selected
parts or models.


**Value:** 10

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
