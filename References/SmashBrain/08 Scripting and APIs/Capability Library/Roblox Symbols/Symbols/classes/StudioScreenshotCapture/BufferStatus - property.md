---
title: StudioScreenshotCapture.BufferStatus — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StudioScreenshotCapture/properties/StudioScreenshotCapture.BufferStatus
owner: StudioScreenshotCapture
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StudioScreenshotCapture.yaml
source_sha256: 51c9bc7e6aea671f170c0a1be58a67d788267d2d9c668d5e0f99d3e7661c47da
member_sha256: 4cd9e62a6eab56143c6b2fcfe3a39cfcb6abe11a18df481a055bdf77fc5c5446
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioScreenshotCapture.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StudioScreenshotCapture.BufferStatus — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioScreenshotCapture.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#studioscreenshotcapture) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StudioScreenshotCapture.BufferStatus: StudioCaptureBufferStatus
```

Reflects the current state of the capture as its image data is produced.

The [StudioCaptureBufferStatus](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StudioCaptureBufferStatus.md) describing where the capture is in
its lifecycle. Defaults to [StudioCaptureBufferStatus.NotStarted](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StudioCaptureBufferStatus.md), is
set to [StudioCaptureBufferStatus.Pending](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StudioCaptureBufferStatus.md) while the image is being
captured and encoded, becomes [StudioCaptureBufferStatus.Ready](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StudioCaptureBufferStatus.md) once
the image data is available, and becomes
[StudioCaptureBufferStatus.Error](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StudioCaptureBufferStatus.md) if the capture fails. Only when the
value is [StudioCaptureBufferStatus.Ready](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StudioCaptureBufferStatus.md) does
[GetBuffer()](GetBuffer%20-%20method.md) return image data;
otherwise that method raises an error. This property is read-only.

**Type:** `StudioCaptureBufferStatus` — [StudioCaptureBufferStatus](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StudioCaptureBufferStatus.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated"
  ],
  "security": {
    "read": "PluginSecurity",
    "write": "PluginSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": true
  },
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioScreenshotCapture.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StudioScreenshotCapture#BufferStatus) · [Exact member record](../../../Records/Members/a1ecd10d7c9a0f1a84d2.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
