---
title: VideoCapture.FilePath — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/VideoCapture/properties/VideoCapture.FilePath
owner: VideoCapture
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/VideoCapture.yaml
source_sha256: 822633479b3d472d1344b74e9880074b4b8d199eeaa8be9c93059c7cda5475a9
member_sha256: d366bfca5b6e9044d19dcfae645d6143baa907b06ae7708adcc7006f180508ca
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoCapture.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# VideoCapture.FilePath — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoCapture.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#videocapture) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Capture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Capture.md).

### Declaration

```text
VideoCapture.FilePath: string
```

Requires `RobloxScript` security. The local file system path to the
recorded video file.

Requires `RobloxScript` security; experience scripts cannot read it even
when they hold the [VideoCapture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoCapture.md) object. Absolute path on the
user's device to the video file this capture represents: the temporary
file while recording is in progress, or, after
[PromptSaveCapturesToGallery()](../CaptureService/PromptSaveCapturesToGallery%20-%20method.md),
the permanent gallery location. Defaults to an empty string until a
recording has produced a video file.

**Type:** `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated"
  ],
  "security": {
    "read": "RobloxScriptSecurity",
    "write": "RobloxScriptSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": true
  },
  "capabilities": [
    "Capture"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoCapture.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/VideoCapture#FilePath) · [Exact member record](../../../Records/Members/7279b9052bef02b4741f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
