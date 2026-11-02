---
title: StudioScreenshotCapture.BufferFormat — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StudioScreenshotCapture/properties/StudioScreenshotCapture.BufferFormat
owner: StudioScreenshotCapture
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StudioScreenshotCapture.yaml
source_sha256: 51c9bc7e6aea671f170c0a1be58a67d788267d2d9c668d5e0f99d3e7661c47da
member_sha256: a5ddabb1b8ce810d869c10c3589db0f9cd0c77846c50b603573f474bb1ace147
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioScreenshotCapture.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StudioScreenshotCapture.BufferFormat — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioScreenshotCapture.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#studioscreenshotcapture) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StudioScreenshotCapture.BufferFormat: StudioCaptureScreenshotFormat
```

The pixel format of the image data returned by
[GetBuffer()](GetBuffer%20-%20method.md).

The [StudioCaptureScreenshotFormat](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StudioCaptureScreenshotFormat.md) the capture's image data is
encoded in, and therefore the format of the buffer returned by
[GetBuffer()](GetBuffer%20-%20method.md). Defaults to
[StudioCaptureScreenshotFormat.RGBA8](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StudioCaptureScreenshotFormat.md), in which the buffer holds four
bytes (red, green, blue, alpha) per pixel; when
[StudioCaptureScreenshotFormat.PNG](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StudioCaptureScreenshotFormat.md), the buffer holds a PNG-encoded
image. This property is read-only and reflects the `Format` requested when
the capture was created.

**Type:** `StudioCaptureScreenshotFormat` — [StudioCaptureScreenshotFormat](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StudioCaptureScreenshotFormat.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioScreenshotCapture.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StudioScreenshotCapture#BufferFormat) · [Exact member record](../../../Records/Members/db99d4c284d2820d6621.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
