---
title: VideoPlayer.AutoLoadInStudio — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/VideoPlayer/properties/VideoPlayer.AutoLoadInStudio
owner: VideoPlayer
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/VideoPlayer.yaml
source_sha256: 1a55c7438f7faf773f9f2727cea9a7643435e77100bd5e731be195b9a1de67a7
member_sha256: c7be32b1365004c7e42cf0c790cc1ec36c2c32f240de58e19c097d20edcc8c25
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoPlayer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# VideoPlayer.AutoLoadInStudio — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoPlayer.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#videoplayer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
VideoPlayer.AutoLoadInStudio: boolean
```

Loads the [VideoContent](VideoContent%20-%20property.md) while in Studio
Edit mode.

By default, [VideoContent](VideoContent%20-%20property.md) does not load
while in Studio Edit mode and shows no output when wired to
[VideoDisplay](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VideoDisplay.md) to reduce studio memory usage. Toggle this option to
load [VideoContent](VideoContent%20-%20property.md) while in Studio Edit
mode.

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated",
    "NotScriptable"
  ],
  "security": {
    "read": "None",
    "write": "RobloxScriptSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "Debug",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "Audio",
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/VideoPlayer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/VideoPlayer#AutoLoadInStudio) · [Exact member record](../../../Records/Members/6aae8daa52f21aa9f1d2.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
