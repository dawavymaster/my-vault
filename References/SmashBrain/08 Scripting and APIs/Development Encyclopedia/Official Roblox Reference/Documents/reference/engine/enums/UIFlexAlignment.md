---
title: UIFlexAlignment — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/UIFlexAlignment.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UIFlexAlignment.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UIFlexAlignment

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UIFlexAlignment.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

In a [UIListLayout](../classes/UIListLayout.md) flex layout, specifies how to distribute extra space
in the parent container.


In a [UIListLayout](../classes/UIListLayout.md) flex layout, specifies how to distribute extra
horizontal space in a [HorizontalFlex](../classes/UIListLayout.md)
layout or vertical space in a [VerticalFlex](../classes/UIListLayout.md)
layout.


## Items

### None

No flex behavior; siblings maintain their defined width or height.


**Value:** 0

### Fill

Siblings resize to fill the entire parent container, overriding their
defined width or height.


**Value:** 1

### SpaceAround

Siblings maintain their defined width or height. Equal spacing is added on
both sides of each sibling.


**Value:** 2

### SpaceBetween

Siblings maintain their defined width or height. Equal spacing is added
**between** siblings, but no additional space is added **around**
siblings.


**Value:** 3

### SpaceEvenly

Siblings maintain their defined width or height. Equal spacing is added
both **between** and **around** siblings.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
