---
title: PluginConnectionService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PluginConnectionService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginConnectionService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PluginConnectionService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginConnectionService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

This service is used by plugins to communicate with other instances of
themselves running in other data models.


This service is used by plugins to communicate with other instances of
themselves running in other data models (e.g. a plugin in the Studio edit data
model can communicate with the instance of that same plugin in the Studio
playtest Server data model). Plugins can retrieve [PluginConnection](PluginConnection.md)
objects from this service, which provide an API for sending messages across
the data model boundary. All access to this class is restricted to Plugin
security. The command bar is not currently supported.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

**Code Samples:** ["plugin-connection-echo"]

## Methods

### PluginConnectionService:CanHaveConnectionType

Checks if the current data model context can ever have connections of a
given type.


Checks if the current data model can potentially have connections of a
given [PluginConnectionTargetType](../enums/PluginConnectionTargetType.md). Note that it is possible for this
function to return true even if no such connections currently exist.


**Parameters**

- type (`PluginConnectionTargetType`): The connection type to check.


**Returns**

- result (`boolean`): Whether the current data model can potentially have connections of the
given type.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### PluginConnectionService:GetPluginConnectionsOfType

Returns a list of currently connected [PluginConnection](PluginConnection.md) objects
with the given connection type.


Returns a list of currently connected [PluginConnection](PluginConnection.md) objects
with the given connection type. Each `PluginConnection` from this list
will initially have their `Connected` property set to true and correspond
to a connected data model related to the current data model according to
their [PluginConnectionTargetType](../enums/PluginConnectionTargetType.md). For example, an edit data model
may have [PluginConnectionTargetType.Test](../enums/PluginConnectionTargetType.md) connections to communicate
with its ongoing playtest data models, and each test data model will have
an [PluginConnectionTargetType.Edit](../enums/PluginConnectionTargetType.md) connection back to its edit data
model.


**Parameters**

- type (`PluginConnectionTargetType`): The connection type to check.


**Returns**

- result (`List<PluginConnection>`): An array of the currently connected [PluginConnection](PluginConnection.md) objects
with that target type.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

## Events

### PluginConnectionService.Connected

Fires just after a new [PluginConnection](PluginConnection.md) successfully connects.


Fires just after a new [PluginConnection](PluginConnection.md) successfully connects.
Plugins may listen for this signal to learn when a new data model that
they can communicate with becomes available.

Note: On startup, it is possible some
[PluginConnections](PluginConnection.md) already exist. Plugins should
query [PluginConnectionService:GetPluginConnectionsOfType()](PluginConnectionService.md) for
each type they are interested in after connecting to this function.


**Parameters**

- conn (`PluginConnection`): The newly connected [PluginConnection](PluginConnection.md).


**Security:** PluginSecurity

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#pluginconnectionservice) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
