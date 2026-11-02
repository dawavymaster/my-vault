---
title: InputBindingType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/InputBindingType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/InputBindingType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# InputBindingType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/InputBindingType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

This enum is used by [InputBinding.Type](../classes/InputBinding.md) to determine whether the
binding responds to hardware input or is driven programmatically.


This enum is used by [InputBinding.Type](../classes/InputBinding.md) to determine whether the
[InputBinding](../classes/InputBinding.md) responds to hardware input devices or is driven
programmatically via [InputBinding:Fire()](../classes/InputBinding.md).


## Items

### Automatic

The [InputBinding](../classes/InputBinding.md) responds to physical input devices (keyboard,
mouse, gamepad, touch) based on its [KeyCode](../classes/InputBinding.md)
or composite direction properties. This is the default.


**Value:** 0

### Scriptable

The [InputBinding](../classes/InputBinding.md) ignores hardware input and instead receives state
updates exclusively through the [InputBinding:Fire()](../classes/InputBinding.md) method.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
