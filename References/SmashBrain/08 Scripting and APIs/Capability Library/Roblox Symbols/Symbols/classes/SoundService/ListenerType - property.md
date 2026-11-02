---
title: SoundService.ListenerType — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SoundService/properties/SoundService.ListenerType
owner: SoundService
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SoundService.yaml
source_sha256: 74139a1816b5901b0b2482b67e809a08c60563e474d579a6a4c6116f1d586355
member_sha256: 4087c164823c4da595915b5aa2fcfeef35d3c5ef7b29faaa5b39421e754e1217
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SoundService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SoundService.ListenerType — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SoundService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#soundservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
SoundService.ListenerType: ListenerType
```

The current listener type used by 3D [Sounds](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) to determine
where they will be heard from.

The listener type for any 3D [Sounds](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) in the experience,
effectively the point from which 3D [Sound](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) audio in the experience
is heard by the player. For [Sounds](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) parented to a
[BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) or [Attachment](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Attachment.md), the listener influences the volume
and left/right balance of a playing sound. By default, this listener is
set to [Workspace.CurrentCamera](../Workspace/CurrentCamera%20-%20property.md).

Note that this does not affect the listener location when using the
advanced audio system; see [AudioListener](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioListener.md) for a way to set the
listener location within that system.

This property may not yet be enabled for all creators. Until full rollout,
use [SoundService:GetListener()](GetListener%20-%20method.md) and
[SoundService:SetListener()](SetListener%20-%20method.md) instead.

**Type:** `ListenerType` — [ListenerType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ListenerType.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Listening",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Audio"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SoundService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SoundService#ListenerType) · [Exact member record](../../../Records/Members/c49b410723a728e0d5a8.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
