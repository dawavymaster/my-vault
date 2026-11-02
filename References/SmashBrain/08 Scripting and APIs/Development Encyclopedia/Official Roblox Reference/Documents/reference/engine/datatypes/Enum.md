---
title: Enum — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/Enum.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Enum.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Enum

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Enum.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A data type that represents an individual enum.


The [Enum](Enum.md) data type represents an individual enum in Roblox. An
individual enum can be indexed through the [Enums](Enums.md) type, via the name
of the enum itself.


## Methods

### Enum:GetEnumItems

Returns an array of all [EnumItem](EnumItem.md) options available for this
enum.


Returns an array of all the [EnumItem](EnumItem.md) options available for this
enum.


**Returns**

- result (`Array`): An array of all [EnumItem](EnumItem.md) values belonging to this enum.


### Enum:FromName

Converts an enum name to an [Enum](Enum.md).


Returns either the converted [Enum](Enum.md) or `nil`.


**Parameters**

- name (`string`): The name of the EnumItem to look up in this enum.


**Returns**

- result (`Enum | nil`): The [EnumItem](EnumItem.md) whose Name matches the given string, or nil if
no match exists.


### Enum:FromValue

Converts an enum value to an [Enum](Enum.md).


Returns either the converted [Enum](Enum.md) or `nil`.


**Parameters**

- value (`number`): The integer value of the EnumItem to look up in this enum.


**Returns**

- result (`Enum | nil`): The [EnumItem](EnumItem.md) whose integer value matches the given number,
or nil if no match exists.

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#enum) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
