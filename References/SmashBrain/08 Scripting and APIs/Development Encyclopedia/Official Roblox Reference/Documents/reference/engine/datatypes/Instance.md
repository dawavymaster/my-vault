---
title: Instance — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/Instance.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Instance.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Instance

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Instance.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Holds the constructor for Instances.


The [Instance](../classes/Instance.md) data type holds constructors for [Instance](../classes/Instance.md)
objects.


## Constructors

### Instance.new

Returns an [Instance](../classes/Instance.md) of the specified class.


Creates a new [Instance](../classes/Instance.md) of type `className`. Abstract classes and
services cannot be created with this constructor.

Note that when the [Parent](../classes/Instance.md) of an object is set,
Luau listens to a variety of different property changes for replication,
rendering, and physics. For performance reasons, it's recommended to set
the instance's [Parent](../classes/Instance.md) property **last** when
creating new objects, instead of specifying the second argument (`parent`)
of this constructor.

```lua
local Workspace = game:GetService("Workspace")

-- Set new instance's parent last (recommended)
local part = Instance.new("Part")
part.Position = Vector3.new(0, 10, 0)
part.Parent = Workspace

-- Set new instance's parent in constructor (discouraged)
local part = Instance.new("Part", Workspace)
part.Position = Vector3.new(0, 10, 0)
```


**Parameters**

- className (`string`): Class name of the new instance to create.


- parent (`Instance?`): Optional object to parent the new instance to. Not recommended for
performance reasons (see description above).


### Instance.fromExisting

Returns an [Instance](../classes/Instance.md) which is a copy of an existing
[Instance](../classes/Instance.md).


Creates a new object with the same type and property values as an existing
object. In most cases using [Instance:Clone()](../classes/Instance.md) is more appropriate,
but this constructor is useful when implementing low‑level libraries or
systems.

There are two behavioral differences between this constructor and the
[Instance:Clone()](../classes/Instance.md) method:

- This constructor will not copy any of the descendant
  [Instances](../classes/Instance.md) parented to the existing object.

- This constructor will return a new object even if the existing object
  had [Instance.Archivable](../classes/Instance.md) set to `false`.


**Parameters**

- existingInstance (`Instance`): The existing [Instance](../classes/Instance.md) to copy property values from.

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#instance) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
