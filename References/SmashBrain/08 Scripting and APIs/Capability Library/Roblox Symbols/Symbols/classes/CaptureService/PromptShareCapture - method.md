---
title: CaptureService:PromptShareCapture — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/CaptureService/methods/CaptureService:PromptShareCapture
owner: CaptureService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/CaptureService.yaml
source_sha256: 2de3ede844dee58542f0bb79049f4a3d815f21f9c771f8d9bffd70424de02461
member_sha256: fcb8d560be7daf281370d75395217280dc6d16f983919f32d74fa90fb414bbf3
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CaptureService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CaptureService:PromptShareCapture — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CaptureService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#captureservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
CaptureService:PromptShareCapture(captureContent: Content, launchData: string, onAcceptedCallback: Function, onDeniedCallback: Function) -> ()
```

Prompts the user to share a specified capture.

This method prompts the user to share the capture identified by the
provided `contentId` or [Capture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Capture.md) object using the native share
sheet on their device.

The capture is shared along with an invite link to the experience when
supported. Not all devices support including both a screenshot or video
and an invite link.

The `launchData` will be available in the `launchData` field for users who
join through the invite link.

For users or devices who are not eligible to use share sheets, this method
prompts them to download the capture instead.

### Parameters

**captureContent** — `Content` — [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) containing a `contentId` or [Capture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Capture.md)
object.

**launchData** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An optional string to include as launch data in the invite link.

**onAcceptedCallback** — `Function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An optional callback function invoked if the user accepts sharing.

**onDeniedCallback** — `Function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An optional callback function invoked if the user denies sharing.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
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
  "CaptureService-PromptShareCapture"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CaptureService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/CaptureService#PromptShareCapture) · [Exact member record](../../../Records/Members/08f59fabe30ee447dd6e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
