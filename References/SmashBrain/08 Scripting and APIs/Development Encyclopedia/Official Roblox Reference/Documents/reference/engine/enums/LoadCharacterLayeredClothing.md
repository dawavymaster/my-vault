---
title: LoadCharacterLayeredClothing — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/LoadCharacterLayeredClothing.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/LoadCharacterLayeredClothing.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# LoadCharacterLayeredClothing

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/LoadCharacterLayeredClothing.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates whether characters spawning into an experience will have layered
clothing accessories equipped on them.


Indicates whether characters spawning into an experience will have layered
clothing accessories equipped on them (Although
[MeshPartHeadsAndAccessories](MeshPartHeadsAndAccessories.md) also need to be enabled). This is set in
[StarterPlayer.LoadCharacterLayeredClothing](../classes/StarterPlayer.md).


## Items

### Default

The behavior of the default setting is not constant. It can mean Disabled
or Enabled depending on what the global back-end flag settings are
currently.


**Value:** 0

### Disabled

This means layered clothing will not be equipped on characters in the
experience.


**Value:** 1

### Enabled

This means layered clothing will be equipped on characters in the
experience (Although [MeshPartHeadsAndAccessories](MeshPartHeadsAndAccessories.md) also need to be
enabled for the experience).


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
