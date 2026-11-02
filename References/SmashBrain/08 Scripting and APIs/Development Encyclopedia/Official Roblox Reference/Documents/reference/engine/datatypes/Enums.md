---
title: Enums — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/Enums.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Enums.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Enums

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Enums.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A root access point of all [Enums](Enum.md).


The [Enums](Enums.md) data type, more commonly known as [Enum](Enum.md) by its
global variable in Luau), acts as the root access point for all available
enums on Roblox. All enums on Roblox are indexed via their name through this
data type, and developers can also utilize the `GetEnums()` method to get a
list of all enums on Roblox.


## Methods

### Enums:GetEnums

Returns an array of all [Enums](Enum.md).


Returns an array containing all available [Enums](Enum.md) on Roblox.


**Returns**

- result (`Array`):

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)
