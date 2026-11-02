---
title: StyleLink — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/StyleLink.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleLink.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StyleLink

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleLink.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Links a [StyleSheet](StyleSheet.md) to the instance tree whose root is the parent of
the `StyleLink`.


Links a [StyleSheet](StyleSheet.md) to the instance tree whose root is the parent of
the `StyleLink`. For example, placing a `StyleLink` under a [ScreenGui](ScreenGui.md)
applies the referenced [StyleSheet](StyleSheet.md) to both the [ScreenGui](ScreenGui.md) and
all of the [GuiObjects](GuiObject.md) within it. Only one [StyleSheet](StyleSheet.md)
can apply to a given tree.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/StyleLink-Propagation.png)


**Inherits:** [Instance](Instance.md)

**Memory Category:** Gui

## Properties

### StyleLink.StyleSheet

The [StyleSheet](StyleSheet.md) to link to the parent such that the parent's
descendants are styled accordingly.


The [StyleSheet](StyleSheet.md) to link to the parent such that the parent's
descendants are styled accordingly.


**Type:** StyleSheet

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
