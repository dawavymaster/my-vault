---
title: CaptureService:CheckUploadCaptureStatusAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/CaptureService/methods/CaptureService:CheckUploadCaptureStatusAsync
owner: CaptureService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/CaptureService.yaml
source_sha256: 2de3ede844dee58542f0bb79049f4a3d815f21f9c771f8d9bffd70424de02461
member_sha256: b4a16329928b1d6826b6bc2994a3be1b9f1ea5422ad16623dcbe09fede845024
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CaptureService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CaptureService:CheckUploadCaptureStatusAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CaptureService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#captureservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
CaptureService:CheckUploadCaptureStatusAsync(token: string) -> Tuple
```

Polls the status of an in-progress capture upload started by
[StartUploadCaptureAsync()](StartUploadCaptureAsync%20-%20method.md).

Client-side function that checks the status of a capture upload started
with
[StartUploadCaptureAsync()](StartUploadCaptureAsync%20-%20method.md),
using the returned `token`. Returns a tuple of the current
[UploadCaptureResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UploadCaptureResult.md) and, once the upload finishes successfully, the
asset ID of the uploaded capture.

Poll until a terminal state. While processing, the result is
[UploadCaptureResult.UploadPending](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UploadCaptureResult.md) and the asset ID is `0`.
[UploadCaptureResult.Success](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UploadCaptureResult.md) includes the final asset ID;
[UploadCaptureResult.CaptureModerated](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UploadCaptureResult.md) means moderation rejected the
capture; [UploadCaptureResult.UploadFailed](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UploadCaptureResult.md) means the upload did not
complete.

### Parameters

**token** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The token returned by
[StartUploadCaptureAsync()](StartUploadCaptureAsync%20-%20method.md)
that identifies the in-progress upload.

### Returns

**Result 1** — `Tuple`

Tuple of (result: [UploadCaptureResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UploadCaptureResult.md), assetId: `number`)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Capture"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CaptureService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/CaptureService#CheckUploadCaptureStatusAsync) · [Exact member record](../../../Records/Members/7c675782853afff0c1c8.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
