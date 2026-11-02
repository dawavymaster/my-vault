---
title: StudioScreenshotCapture:GetBuffer — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StudioScreenshotCapture/methods/StudioScreenshotCapture:GetBuffer
owner: StudioScreenshotCapture
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StudioScreenshotCapture.yaml
source_sha256: 51c9bc7e6aea671f170c0a1be58a67d788267d2d9c668d5e0f99d3e7661c47da
member_sha256: 2eed47fddf419feafe3be09322e8a5246b9287cc5f4ba16b5bb2a12724d2ae36
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioScreenshotCapture.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StudioScreenshotCapture:GetBuffer — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioScreenshotCapture.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#studioscreenshotcapture) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StudioScreenshotCapture:GetBuffer() -> buffer
```

Returns the captured image data as a buffer in the capture's pixel format.

Returns the captured screenshot as a `buffer` encoded in the capture's
[BufferFormat](BufferFormat%20-%20property.md). This method
only succeeds when
[BufferStatus](BufferStatus%20-%20property.md) is
[StudioCaptureBufferStatus.Ready](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StudioCaptureBufferStatus.md); if the image is not yet available
or the capture failed, it raises an error instead of returning a buffer.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `buffer` — [buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md)

A buffer containing the captured image data in the capture's
[BufferFormat](BufferFormat%20-%20property.md).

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

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioScreenshotCapture.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StudioScreenshotCapture#GetBuffer) · [Exact member record](../../../Records/Members/061c420f4aebb2fb7024.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
