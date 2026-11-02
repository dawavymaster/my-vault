---
title: ChangeHistoryService.OnRecordingFinished — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ChangeHistoryService/events/ChangeHistoryService.OnRecordingFinished
owner: ChangeHistoryService
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ChangeHistoryService.yaml
source_sha256: 95fe52effe8142a5d802bd8855da4d1046b0742b2e8bbe4a0366c78fe0567520
member_sha256: df74fc146ac022d32ec7f6e83a80a6baf1c5802798efd8fad602146abcb18f56
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChangeHistoryService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ChangeHistoryService.OnRecordingFinished — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChangeHistoryService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#changehistoryservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ChangeHistoryService.OnRecordingFinished(name: string, displayName: string?, identifier: string?, operation: FinishRecordingOperation, finalOptions: Dictionary?)
```

Fired when the user completes an action. Parameters come from
[TryBeginRecording()](TryBeginRecording%20-%20method.md) and
[FinishRecording()](FinishRecording%20-%20method.md).

Fires when a recording started with
[TryBeginRecording()](TryBeginRecording%20-%20method.md) is
completed through
[FinishRecording()](FinishRecording%20-%20method.md). The
`operation` argument reports how the recording was finished (`Commit`,
`Cancel`, or `Append`), and `finalOptions` is the optional table that was
passed to `FinishRecording()`.

### Parameters

**name** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Name of the action being performed suitable for logging and coding
purposes.

**displayName** — `string?` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Name of the action being performed to display to the user.

**identifier** — `string?` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The identifier for the recording.

**operation** — `FinishRecordingOperation` — [FinishRecordingOperation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FinishRecordingOperation.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [FinishRecordingOperation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FinishRecordingOperation.md) that completed the recording,
either `Commit`, `Cancel`, or `Append`.

**finalOptions** — `Dictionary?`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Optional table from
[ FinishOperation()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChangeHistoryService.md).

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChangeHistoryService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ChangeHistoryService#OnRecordingFinished) · [Exact member record](../../../Records/Members/966822cd45fad24d3629.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
