---
title: GuiState — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/GuiState.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/GuiState.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# GuiState

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/GuiState.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the current interaction state of a [GuiObject](../classes/GuiObject.md).


Describes the current input state of a [GuiObject](../classes/GuiObject.md), as reported by its
read-only [GuiObject.GuiState](../classes/GuiObject.md) property. The engine sets this value
automatically based on user input; it cannot be set from scripts. The value
defaults to [GuiState.Idle](GuiState.md) when the object is not being interacted with.


## Items

### Idle

The GuiObject is idle — neither hovered nor pressed.


**Value:** 0

### Hover

The GUI is being hovered over by the user.


**Value:** 1

### Press

The GUI is being pressed/held down by the user.


**Value:** 2

### NonInteractable

The GUI cannot be interacted with and therefore has no states.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
