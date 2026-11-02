---
title: CanvasGroup — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/CanvasGroup.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CanvasGroup.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CanvasGroup

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CanvasGroup.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Blends descendants as a flattened group with an optional color/transparency
modification.


`CanvasGroup` renders its descendants as a flattened group with
[GroupColor3](CanvasGroup.md) and
[GroupTransparency](CanvasGroup.md) optionally applied to
the rendered result. [UIComponent](UIComponent.md) visual modifiers such as
[UICorner](UICorner.md) and [UIGradient](UIGradient.md) under a `CanvasGroup` will also apply
to the whole group. Note that `CanvasGroup` always has
[ClipsDescendants](GuiObject.md) set to `true` and all
descendants will be clipped outside the group's bounds.

#### Important Notes

- Descendants of `CanvasGroup` will be rendered as a flattened texture only
  when the ancestor [LayerCollector](LayerCollector.md) has its
  [ZIndexBehavior](LayerCollector.md) set to
  [ZIndexBehavior.Sibling](../enums/ZIndexBehavior.md).
- `CanvasGroup` consumes extra texture memory. The quality of the texture and
  total memory usage is limited by the [QualityLevel](../enums/QualityLevel.md) of the client. When
  exceeding the memory cap, `CanvasGroup` will render as a blank texture.
- It's recommended to use `CanvasGroup` with static sizes, otherwise a new
  texture would need to be created to accommodate new sizes.


**Inherits:** [GuiObject](GuiObject.md)

**Memory Category:** Gui

## Properties

### CanvasGroup.GroupColor3

Color tint that applies to the rendered group.


Color tint that applies to the rendered group.


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### CanvasGroup.GroupTransparency

Transparency that applies to the rendered group.


Transparency that applies to the rendered group.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
