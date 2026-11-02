---
title: PluginConnectionService.Connected — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PluginConnectionService/events/PluginConnectionService.Connected
owner: PluginConnectionService
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PluginConnectionService.yaml
source_sha256: ba418859a8646f72a7e97813c6f3f1de3eb65b4acd6802c129d1b9185faa8022
member_sha256: cf1fd69db97591aaa63646b97b38e24ebc964518aeea0132c80fd86d97319c49
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginConnectionService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PluginConnectionService.Connected — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginConnectionService.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#pluginconnectionservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PluginConnectionService.Connected(conn: PluginConnection)
```

Fires just after a new [PluginConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginConnection.md) successfully connects.

Fires just after a new [PluginConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginConnection.md) successfully connects.
Plugins may listen for this signal to learn when a new data model that
they can communicate with becomes available.

Note: On startup, it is possible some
[PluginConnections](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginConnection.md) already exist. Plugins should
query [PluginConnectionService:GetPluginConnectionsOfType()](GetPluginConnectionsOfType%20-%20method.md) for
each type they are interested in after connecting to this function.

### Parameters

**conn** — `PluginConnection` — [PluginConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginConnection.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The newly connected [PluginConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginConnection.md).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginConnectionService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PluginConnectionService#Connected) · [Exact member record](../../../Records/Members/c23e6e200d63637385df.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
