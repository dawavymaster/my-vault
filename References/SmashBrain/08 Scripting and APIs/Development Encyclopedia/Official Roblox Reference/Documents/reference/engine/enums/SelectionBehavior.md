---
title: SelectionBehavior — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/SelectionBehavior.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SelectionBehavior.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SelectionBehavior

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SelectionBehavior.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Customization options for gamepad selection when
[GuiBase2d.SelectionGroup](../classes/GuiBase2d.md) is true.


Customization options for gamepad selection when
[GuiBase2d.SelectionGroup](../classes/GuiBase2d.md) is true.


## Items

### Escape

Prioritizes GuiObjects within the same SelectionGroup but allows the
selection to move to other outside GuiObjects if no suitable button is
found.


**Value:** 0

### Stop

Constrains gamepad selection to the SelectionGroup.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
