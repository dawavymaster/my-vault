---
title: ChangeHistoryService:FinishRecording — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ChangeHistoryService/methods/ChangeHistoryService:FinishRecording
owner: ChangeHistoryService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ChangeHistoryService.yaml
source_sha256: 95fe52effe8142a5d802bd8855da4d1046b0742b2e8bbe4a0366c78fe0567520
member_sha256: 21389a5038e430f54a88e6d31a4e41dc5da2ccddb80beb6c8d54931d9997d506
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChangeHistoryService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ChangeHistoryService:FinishRecording — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChangeHistoryService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#changehistoryservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ChangeHistoryService:FinishRecording(identifier: string, operation: FinishRecordingOperation, finalOptions: Dictionary?) -> ()
```

Communicates to Studio that the identified recording is finished and to
take the final operation to complete the recording.

Completes a recording that was started with
[TryBeginRecording()](TryBeginRecording%20-%20method.md). Pass
the `identifier` returned by that call along with an
[FinishRecordingOperation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FinishRecordingOperation.md) describing what to do with the recorded
changes:

- [FinishRecordingOperation.Commit](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FinishRecordingOperation.md) adds the changes to the undo/redo
  history as a new waypoint.
- [FinishRecordingOperation.Cancel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FinishRecordingOperation.md) discards the recording and
  reverts the changes it captured. The `identifier` is ignored for this
  operation, so a plugin can cancel its own in-progress recording without
  knowing the identifier.
- [FinishRecordingOperation.Append](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FinishRecordingOperation.md) merges the recording into the
  waypoint that immediately precedes it rather than creating a new one.

When the recording finishes, this method fires
[OnRecordingFinished](OnRecordingFinished%20-%20event.md),
forwarding the `finalOptions` table. It raises an error if the calling
plugin has no recording in progress, or if `operation` is not
[FinishRecordingOperation.Cancel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FinishRecordingOperation.md) and `identifier` does not match the
active recording. It has no effect when the service is disabled or while
an undo or redo is in progress.

### Parameters

**identifier** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Identifies the recording from the previous call to
[TryBeginRecording()](TryBeginRecording%20-%20method.md).
If the operation is [FinishRecordingOperation.Cancel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FinishRecordingOperation.md), this value
is ignored, and the recording is determined by context.

**operation** — `FinishRecordingOperation` — [FinishRecordingOperation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FinishRecordingOperation.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Specifies the operation to take.

**finalOptions** — `Dictionary?`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Optional table of values to pass to
[OnFinishRecording](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChangeHistoryService.md).

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "ChangeHistoryService-TryBeginRecording1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChangeHistoryService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ChangeHistoryService#FinishRecording) · [Exact member record](../../../Records/Members/e3c5c73e21557af439b6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
