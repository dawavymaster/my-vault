---
title: SecurityCapabilities — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/SecurityCapabilities.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/SecurityCapabilities.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SecurityCapabilities

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/SecurityCapabilities.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A set of [SecurityCapability](../enums/SecurityCapability.md) items. See
[script capabilities](../../../scripting/capabilities.md).


An immutable set of [SecurityCapability](../enums/SecurityCapability.md) values that controls which
engine APIs and actions a script inside a sandboxed container can access.
Assign a `SecurityCapabilities` value to an instance's
[Capabilities](../classes/Instance.md) property to restrict the scripts
beneath it.

Capability enforcement takes effect when
[Workspace.SandboxedInstanceMode](../classes/Workspace.md) is set to
[SandboxedInstanceMode.Experimental](../enums/SandboxedInstanceMode.md).


## Constructors

### SecurityCapabilities.new

Returns a new set of capabilities from zero or more
[SecurityCapability](../enums/SecurityCapability.md) items.


Returns a new set of capabilities from zero or more
[SecurityCapability](../enums/SecurityCapability.md) items.

```lua
local capabilities = SecurityCapabilities.new(Enum.SecurityCapability.Players,
    Enum.SecurityCapability.Animation,
    Enum.SecurityCapability.Basic)

local newScript = Instance.new("Script")
newScript.Capabilities = capabilities
```


**Parameters**

- ... (`SecurityCapability`): Zero or more [SecurityCapability](../enums/SecurityCapability.md) values to include in the new
set.


### SecurityCapabilities.fromCurrent

Returns a new set of capabilities from the capabilities of the calling
function.


Returns a new set of capabilities from the capabilities of the calling
function.


## Methods

### SecurityCapabilities:Add

Returns a new set of capabilities with zero or more additions.


Returns a new set of capabilities with zero or more additions. If you add
[SecurityCapability](../enums/SecurityCapability.md) items that are already present, they are not
duplicated.


**Parameters**

- ... (`SecurityCapability`): Zero or more [SecurityCapability](../enums/SecurityCapability.md) values to add to the set.


**Returns**

- result (`SecurityCapabilities`): A new set containing the union of the original capabilities and the
specified additions.


### SecurityCapabilities:Add

Returns a new set of capabilities with the provided set added.


Returns a new set of capabilities with the provided set added. If you add
[SecurityCapability](../enums/SecurityCapability.md) items that are already present, they are not
duplicated.


**Parameters**

- capabilities (`SecurityCapabilities`): A `SecurityCapabilities` set whose items are added to the original.


**Returns**

- result (`SecurityCapabilities`): A new set containing the union of both sets.


### SecurityCapabilities:Remove

Returns a new set of capabilities with zero or more deletions.


Returns a new set of capabilities with zero or more deletions.
[SecurityCapability](../enums/SecurityCapability.md) items not present in the original set are
ignored.


**Parameters**

- ... (`SecurityCapability`): Zero or more [SecurityCapability](../enums/SecurityCapability.md) values to remove from the set.


**Returns**

- result (`SecurityCapabilities`): A new set with the specified capabilities removed.


### SecurityCapabilities:Remove

Returns a new set of capabilities with the provided set deleted.


Returns a new set of capabilities with the provided set deleted.
[SecurityCapability](../enums/SecurityCapability.md) items not present in the original set are
ignored.


**Parameters**

- capabilities (`SecurityCapabilities`): A `SecurityCapabilities` set whose items are removed from the
original.


**Returns**

- result (`SecurityCapabilities`): 

### SecurityCapabilities:Contains

Returns whether a set of capabilities contains the specified
[SecurityCapability](../enums/SecurityCapability.md) items.


Returns whether a set of capabilities contains the specified
[SecurityCapability](../enums/SecurityCapability.md) items. The set must contain **all** provided
items to return true.


**Parameters**

- ... (`SecurityCapability`): Zero or more [SecurityCapability](../enums/SecurityCapability.md) values to check for membership
in the set.


**Returns**

- result (`boolean`): 

### SecurityCapabilities:Contains

Returns whether a set of capabilities contains another set of
capabilities.


Returns whether a set of capabilities contains another set of
capabilities. The set must contain **all** items in the provided set to
return true.


**Parameters**

- capabilities (`SecurityCapabilities`): A `SecurityCapabilities` set to check for membership in the original
set.


**Returns**

- result (`boolean`):

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#securitycapabilities) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
