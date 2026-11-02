---
title: HumanoidHealthDisplayType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/HumanoidHealthDisplayType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/HumanoidHealthDisplayType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# HumanoidHealthDisplayType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/HumanoidHealthDisplayType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls under what circumstances the [Humanoid](../classes/Humanoid.md) health bar is
displayed.


Controls when the [Humanoid](../classes/Humanoid.md) health bar is displayed. This works in
conjunction with the [Humanoid.MaxHealth](../classes/Humanoid.md) property which must have a
value higher than zero or the health bar doesn't display.


## Items

### DisplayWhenDamaged

The humanoid's health bar is only visible when the humanoid is not at full
health (assuming `MaxHealth` is greater than zero).


**Value:** 0

### AlwaysOn

The humanoid's health bar is always visible (assuming `MaxHealth` is
greater than zero).


**Value:** 1

### AlwaysOff

The humanoid's health bar is never visible.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
