---
title: CaptureService:UploadCaptureAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/CaptureService/methods/CaptureService:UploadCaptureAsync
owner: CaptureService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/CaptureService.yaml
source_sha256: 2de3ede844dee58542f0bb79049f4a3d815f21f9c771f8d9bffd70424de02461
member_sha256: f7303e45faf563880208e389aa5767fc89852a8ef711be59aac87688953d7daa
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CaptureService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CaptureService:UploadCaptureAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CaptureService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#captureservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
CaptureService:UploadCaptureAsync(capture: Capture) -> Tuple
```

Uploads a capture to the asset system and returns the result and asset ID.

This client-side function uploads a capture, like one retrieved from
`ReadCapturesFromGalleryAsync`, to the asset system. It returns a tuple of
the result and the asset ID.

Notes:

- This function will only work properly if the Maturity and Compliance
  questionnaire has been filled out for the experience.
- For video capture types, there is an upload limit of 20 videos per day
  per user; when that limit is exceeded, the result is
  [UploadCaptureResult.UploadQuotaReached](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UploadCaptureResult.md), which lets you
  distinguish quota exhaustion from other failures.
- This function can take up to several minutes to finish executing, and
  the user will need to remain in the experience.

### Parameters

**capture** — `Capture` — [Capture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Capture.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Capture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Capture.md) to upload.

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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "UploadCaptureAsync-example"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CaptureService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/CaptureService#UploadCaptureAsync) · [Exact member record](../../../Records/Members/3308eb95094d9e298e57.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
