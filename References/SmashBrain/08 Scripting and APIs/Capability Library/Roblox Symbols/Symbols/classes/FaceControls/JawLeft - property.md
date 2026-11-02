---
title: FaceControls.JawLeft — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/FaceControls/properties/FaceControls.JawLeft
owner: FaceControls
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/FaceControls.yaml
source_sha256: ef2e9dd53dac6acc5deaf1f2b633fbbf1b24530c932c910755c16ae9de4c208b
member_sha256: 84d0adf1b829984c5e29970e7cd6ac748983b8b48691145c81a71f677c36bb3b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FaceControls.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# FaceControls.JawLeft — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FaceControls.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#facecontrols) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
FaceControls.JawLeft: float
```

Moves mouth and jaw to the left (character left).

Moves the mouth and jaw to the character's left. Like all
[FaceControls](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FaceControls.md) properties, this value is clamped between 0 and 1 and
defaults to 0, meaning no displacement. [FaceControls.JawRight](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FaceControls.md)
applies the opposite displacement, moving the mouth and jaw to the
character's right.

**Type:** `float`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Jaw",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "Animation"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FaceControls.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/FaceControls#JawLeft) · [Exact member record](../../../Records/Members/4b84ff0f7c0fbfc4450d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
