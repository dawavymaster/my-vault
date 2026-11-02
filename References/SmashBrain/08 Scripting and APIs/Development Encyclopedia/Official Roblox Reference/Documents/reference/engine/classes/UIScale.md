---
title: UIScale — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/UIScale.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIScale.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UIScale

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIScale.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An object that acts as a multiplier for the size of the parent UI element's
scale.


A UIScale object simply contains a number that is used to multiply the
[GuiBase2d.AbsoluteSize](GuiBase2d.md) of the parent UI element. This number is stored
in [UIScale.Scale](UIScale.md).


**Inherits:** [UIComponent](UIComponent.md)

**Memory Category:** Instances

**Code Samples:** ["UI-Scale-Demo"]

## Properties

### UIScale.Scale

Determines the multiplier to apply to the parent UI element's size.


The Scale property determines the multiplier used on the parent UI
element's [GuiBase2d.AbsoluteSize](GuiBase2d.md). When set to 0.5, an AbsoluteSize
of {0, 200}, {0, 50} becomes {0, 100}, {0, 25}. Similarly, when set to 2,
such an AbsoluteSize would become {0, 400}, {0, 100}.


**Code Samples:** ["UI-Scale-Demo"]

**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#uiscale) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
