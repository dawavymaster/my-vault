---
title: ListenerType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ListenerType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ListenerType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ListenerType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ListenerType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Defines where and how the listener is positioned when picking up spatial
audio.


Defines where and how the listener is positioned when picking up spatial
audio. Used in [SoundService.SetListener](../classes/SoundService.md) and
[SoundService.GetListener](../classes/SoundService.md).


## Items

### Camera

Uses the world CFrame of `workspace.CurrentCamera`.


**Value:** 0

### CFrame

Uses a specified world CFrame.


**Value:** 1

### ObjectPosition

Uses the world position of an instance and the rotation of
`workspace.CurrentCamera`.


**Value:** 2

### ObjectCFrame

Uses the world CFrame from an instance.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
