---
title: RBXScriptConnection — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/RBXScriptConnection.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RBXScriptConnection.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RBXScriptConnection

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RBXScriptConnection.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A connection between an [RBXScriptSignal](RBXScriptSignal.md) and a function.


The `RBXScriptConnection` data type is a special object returned by the
[Connect()](RBXScriptSignal.md) method of an event
([RBXScriptSignal](https://create.roblox.com/docs/reference/engine/datatypes/RBXScriptSignal.md%29). This is used primarily to disconnect a listener
from an [RBXScriptSignal](RBXScriptSignal.md).

```lua
local part = Instance.new("Part")
-- Store reference to the RBXScriptConnection so it can be disconnected later
local connection : RBXScriptConnection = part.Touched:Connect(function(otherPart)
    print("Hello world!")
end)
-- Disconnect when the connection is no longer needed
connection:Disconnect()
```


## Properties

### RBXScriptConnection.Connected

The state of the RBXScriptConnection.


Describes whether or not the connection is still alive. This becomes
`false` if [Disconnect()](RBXScriptConnection.md) is
called.


**Type:** bool

## Methods

### RBXScriptConnection:Disconnect

Disconnects the connection from the event.


Disconnects the connection from the event.


**Returns**

- result (`()`):

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#rbxscriptconnection) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
