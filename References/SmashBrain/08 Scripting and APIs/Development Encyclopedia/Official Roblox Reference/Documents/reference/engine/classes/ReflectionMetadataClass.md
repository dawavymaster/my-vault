---
title: ReflectionMetadataClass — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ReflectionMetadataClass.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ReflectionMetadataClass.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ReflectionMetadataClass

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ReflectionMetadataClass.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Registers information about a class, and its members. Should be parented to
[ReflectionMetadataClasses](ReflectionMetadataClasses.md).


Registers information about a class, and its members. Should be parented to
[ReflectionMetadataClasses](ReflectionMetadataClasses.md)


**Inherits:** [ReflectionMetadataItem](ReflectionMetadataItem.md)

**Memory Category:** Instances

## Properties

### ReflectionMetadataClass.ExplorerImageIndex

A number index, which refers to a specific class icon.


A number index, which refers to a specific class icon.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Reflection

**Serialization:** {"can_load": true, "can_save": true}

### ReflectionMetadataClass.ExplorerOrder

Determines how this class is sorted in the Explorer compared to other
classes.


Determines how this class is sorted in the Explorer compared to other
classes.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Reflection

**Serialization:** {"can_load": true, "can_save": true}

### ReflectionMetadataClass.Insertable

Toggles whether or not this object can be inserted through the Advanced
Objects menu.


Toggles whether or not this object can be inserted through the Advanced
Objects menu.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Reflection

**Serialization:** {"can_load": true, "can_save": true}

### ReflectionMetadataClass.PreferredParent

Sets the class that this class would prefer parenting to.


Sets the class that this class would prefer parenting to.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Reflection

**Serialization:** {"can_load": true, "can_save": true}

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
