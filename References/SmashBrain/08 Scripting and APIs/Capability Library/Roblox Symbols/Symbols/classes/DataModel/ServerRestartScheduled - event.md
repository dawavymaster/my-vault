---
title: DataModel.ServerRestartScheduled — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DataModel/events/DataModel.ServerRestartScheduled
owner: DataModel
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DataModel.yaml
source_sha256: 6ccd3a610059f42a9384fddbb5fb2daa45fc687c813f83d168b5e0343d5503a5
member_sha256: f8d0d5cc108702854b3c44fbc2777b8eb17bc6a3a656a6978aab6dedea36452d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataModel.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DataModel.ServerRestartScheduled — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#datamodel) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [ServiceProvider](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ServiceProvider.md).

### Declaration

```text
DataModel.ServerRestartScheduled(restartTime: DateTime, source: CloseReason, attributes: Dictionary)
```

Fires on the server when the server has been scheduled to restart.
Provides the scheduled restart time, source, and custom attributes.

Fires when the server has been scheduled to restart, for example when you
restart servers from the Creator Hub or
[Open Cloud](https://create.roblox.com/docs/cloud/reference/features/universes#Restarts_LaunchRestart)
to [release an experience update](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/projects/update-games.md), or
when Roblox needs to restart servers for infrastructure maintenance.

You can use this event to inform players on the server of the impending
restart. You could then let them save their progress or teleport them to
updated servers at the most convenient time for your game.

### Parameters

**restartTime** — `DateTime` — [DateTime](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/DateTime.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A [DateTime](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/DateTime.md) indicating when the server is scheduled to shut
down. The actual restart may happen slightly after this projected
time, but not before.

**source** — `CloseReason` — [CloseReason](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CloseReason.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An [CloseReason](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CloseReason.md) describing what triggered the restart. The value
will be [CloseReason.DeveloperUpdate](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CloseReason.md) for experience updates, and
[CloseReason.RobloxMaintenance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CloseReason.md) for server maintenance updates.

**attributes** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A dictionary of developer-supplied metadata associated with the
restart. If no attributes are provided, then this will be an empty
table.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "ServerCommunication"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "DataModel-ServerRestartScheduled1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataModel.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DataModel#ServerRestartScheduled) · [Exact member record](../../../Records/Members/95cbb370b95b687cb71e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
