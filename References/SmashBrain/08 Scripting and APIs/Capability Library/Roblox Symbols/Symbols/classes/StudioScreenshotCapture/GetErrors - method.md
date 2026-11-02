---
title: StudioScreenshotCapture:GetErrors — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StudioScreenshotCapture/methods/StudioScreenshotCapture:GetErrors
owner: StudioScreenshotCapture
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StudioScreenshotCapture.yaml
source_sha256: 51c9bc7e6aea671f170c0a1be58a67d788267d2d9c668d5e0f99d3e7661c47da
member_sha256: 9409982e8e76dc7e3233ea5109e47ca932146d4981f91f4ca8e3d5521da0826f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioScreenshotCapture.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StudioScreenshotCapture:GetErrors — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioScreenshotCapture.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#studioscreenshotcapture) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StudioScreenshotCapture:GetErrors() -> Array
```

Returns an array of error messages recorded during the capture.

Returns an array of the error messages recorded for this capture. The
array is empty when no errors have occurred; when
[BufferStatus](BufferStatus%20-%20property.md) is
[StudioCaptureBufferStatus.Error](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/StudioCaptureBufferStatus.md), it contains one or more messages
describing why the capture or scale failed.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Array`

An array of strings describing any errors that occurred during the
capture.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioScreenshotCapture.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StudioScreenshotCapture#GetErrors) · [Exact member record](../../../Records/Members/dfff4f104ea89967373e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
