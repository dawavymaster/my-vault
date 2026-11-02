---
title: GuiLabel — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/GuiLabel.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiLabel.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# GuiLabel

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiLabel.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An abstract class for non-interactive 2D user interface elements.


GuiLabel is an abstract class that inherits from [GuiObject](GuiObject.md). It is the
base class for [ImageLabel](ImageLabel.md) and [TextLabel](TextLabel.md). Unlike
[GuiButton](GuiButton.md), objects of this type will not register click events, but
instead serve as non-interactive labels. It does not implement any further
properties, events or methods.


**Inherits:** [GuiObject](GuiObject.md)

**Descendants:** [ImageLabel](ImageLabel.md), [TextLabel](TextLabel.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Gui

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
