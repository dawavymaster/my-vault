---
title: StateObjectFieldType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/StateObjectFieldType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/StateObjectFieldType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StateObjectFieldType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/StateObjectFieldType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Identifies the data type of a field in a deprecated `StateObject`; all values
are deprecated and the enum is retained only for backward compatibility.


`StateObjectFieldType` formerly described the data type of a field within a
`StateObject`. All enum values are deprecated. The enum itself is not used by
engine code and is preserved solely so that existing creator scripts that
reference it continue to function. New code should not depend on this enum.


## Items

### Boolean

A boolean field.


**Value:** 0

**Tags:** ["Deprecated"]

### CFrame

A [CFrame](../datatypes/CFrame.md) field.


**Value:** 1

**Tags:** ["Deprecated"]

### Color3

A [Color3](../datatypes/Color3.md) field.


**Value:** 2

**Tags:** ["Deprecated"]

### Float

A floating-point number field.


**Value:** 3

**Tags:** ["Deprecated"]

### Instance

An [Instance](../classes/Instance.md) reference field.


**Value:** 4

**Tags:** ["Deprecated"]

### Random

A [Random](../datatypes/Random.md) field.


**Value:** 5

**Tags:** ["Deprecated"]

### Vector2

A [Vector2](../datatypes/Vector2.md) field.


**Value:** 6

**Tags:** ["Deprecated"]

### Vector3

A [Vector3](../datatypes/Vector3.md) field.


**Value:** 7

**Tags:** ["Deprecated"]

### INVALID

An invalid or unrecognized field type.


**Value:** 8

**Tags:** ["Deprecated"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
