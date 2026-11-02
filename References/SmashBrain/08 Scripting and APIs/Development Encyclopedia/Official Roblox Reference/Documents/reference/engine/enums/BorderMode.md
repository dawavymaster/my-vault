---
title: BorderMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/BorderMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/BorderMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BorderMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/BorderMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used by [GuiObject.BorderMode](../classes/GuiObject.md) to determine where borders are placed.


Determines in what matter the border of a [GuiObject](../classes/GuiObject.md) is laid out
relative to its actual dimensions. It is used by the property of the same
name, [GuiObject.BorderMode](../classes/GuiObject.md).


## Items

### Outline

As [GuiObject.BorderSizePixel](../classes/GuiObject.md) increases, the border grows outward.
The dimensions of the GuiObject's contents do not change.


**Value:** 0

### Middle

As [GuiObject.BorderSizePixel](../classes/GuiObject.md) increases, the border grows evenly
inward and outward. The dimensions of the GuiObject's contents are reduced
at a 1:1 ratio.


**Value:** 1

### Inset

As [GuiObject.BorderSizePixel](../classes/GuiObject.md) increases, the border grows evenly
inward only. The dimensions of the GuiObject's contents are reduced at a
1:2 ratio.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
