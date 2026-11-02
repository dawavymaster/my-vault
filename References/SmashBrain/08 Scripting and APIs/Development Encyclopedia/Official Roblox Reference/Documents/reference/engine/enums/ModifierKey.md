---
title: ModifierKey — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ModifierKey.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ModifierKey.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ModifierKey

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ModifierKey.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Identifies a keyboard modifier key for use with
[InputObject:IsModifierKeyDown()](../classes/InputObject.md).


Identifies keyboard modifier keys. Pass a value to
[InputObject:IsModifierKeyDown()](../classes/InputObject.md) to test whether that modifier is held
during an input event. Left and right physical variants map to the same value
(for example, both Shift keys report as [ModifierKey.Shift](https://create.roblox.com/docs/reference/engine/enums/ModifierKey.md%29).


## Items

### Shift

The Shift key (left or right Shift key).


**Value:** 0

### Ctrl

The Control key (left or right Ctrl key).


**Value:** 1

### Alt

The Alt key (left or right Alt/Option key).


**Value:** 2

### Meta

The Meta key (the Windows key on Windows, or the Command key on macOS).


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
