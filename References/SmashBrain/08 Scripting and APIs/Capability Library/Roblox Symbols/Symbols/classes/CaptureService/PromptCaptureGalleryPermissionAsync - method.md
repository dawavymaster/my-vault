---
title: CaptureService:PromptCaptureGalleryPermissionAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/CaptureService/methods/CaptureService:PromptCaptureGalleryPermissionAsync
owner: CaptureService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/CaptureService.yaml
source_sha256: 2de3ede844dee58542f0bb79049f4a3d815f21f9c771f8d9bffd70424de02461
member_sha256: 17067e70c09c06bdce5d9a0afcc1e25c4e1bd48dc1a4f566a552b59867548f45
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CaptureService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CaptureService:PromptCaptureGalleryPermissionAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CaptureService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#captureservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
CaptureService:PromptCaptureGalleryPermissionAsync(captureGalleryPermission: CaptureGalleryPermission) -> boolean
```

Prompts the user for permission to access their local capture gallery.

This client-side function prompts a user for permission to access their
local captures. Once they have accepted or rejected the prompt, it returns
a boolean representing their choice. This function is a necessary
prerequisite to `ReadCapturesFromGalleryAsync` and `UploadCaptureAsync`,
as both of these require gallery permissions to work.

### Parameters

**captureGalleryPermission** — `CaptureGalleryPermission` — [CaptureGalleryPermission](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CaptureGalleryPermission.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An [CaptureGalleryPermission](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CaptureGalleryPermission.md) representing the type of access for
which the user will be prompted.

### Returns

**Result 1** — `boolean`

A boolean representing whether or not the user has allowed access to
their captures.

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
  "PromptCaptureGalleryPermissionAsync-example"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CaptureService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/CaptureService#PromptCaptureGalleryPermissionAsync) · [Exact member record](../../../Records/Members/bfe82316781e5c607790.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
