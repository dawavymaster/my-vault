---
title: ApplyShadowMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ApplyShadowMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ApplyShadowMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ApplyShadowMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ApplyShadowMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls which part of a parent UI element a [UIShadow](../classes/UIShadow.md) applies its drop
shadow to.


Controls which part of a parent UI element a [UIShadow](../classes/UIShadow.md) applies its drop
shadow to. The default value is [ApplyShadowMode.Shape](ApplyShadowMode.md), which casts a
shadow from the element's bounding frame. Set the value to
[ApplyShadowMode.Text](ApplyShadowMode.md) to cast the shadow from rendered glyphs instead;
this has no effect if the parent element is not a text-rendering object such
as [TextLabel](../classes/TextLabel.md) or [TextButton](../classes/TextButton.md).


## Items

### Shape

The shadow is applied to the parent element's frame.


**Value:** 0

### Text

The shadow is applied to the parent element's text; no-op if the parent is
not a text element.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
