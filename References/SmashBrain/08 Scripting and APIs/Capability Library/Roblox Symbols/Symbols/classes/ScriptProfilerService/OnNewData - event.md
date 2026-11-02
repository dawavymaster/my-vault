---
title: ScriptProfilerService.OnNewData — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScriptProfilerService/events/ScriptProfilerService.OnNewData
owner: ScriptProfilerService
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScriptProfilerService.yaml
source_sha256: e1d3cff7c506c391969d8f38c1a38a53409c057b552acc1ab22bc6d3b19d3873
member_sha256: 4048674bc8b0d8bccc7fdfacfd2bf1131fea623c367978a3be1a27479a175fe0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptProfilerService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScriptProfilerService.OnNewData — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptProfilerService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#scriptprofilerservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ScriptProfilerService.OnNewData(player: Player, jsonString: string)
```

Fires when a new profiling data snapshot becomes available after a data
request.

Fires when a new profiling snapshot becomes available, in response to
[ClientRequestData()](ClientRequestData%20-%20method.md) or
[ServerRequestData()](ServerRequestData%20-%20method.md). The
data is delivered as a JSON string in `jsonString`; pass it to
[DeserializeJSON()](DeserializeJSON%20-%20method.md) to
obtain a structured table. `player` identifies the client the data came
from, or is `nil` when the data was collected on the server.

### Parameters

**player** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) whose client produced the data, or `nil` for data
collected on the server.

**jsonString** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The profiling data encoded as a JSON string.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptProfilerService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScriptProfilerService#OnNewData) · [Exact member record](../../../Records/Members/ace3eed79d7a5dcb329a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
