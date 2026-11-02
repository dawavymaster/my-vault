---
title: AvatarCreationService.AvatarModerationCompleted — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AvatarCreationService/events/AvatarCreationService.AvatarModerationCompleted
owner: AvatarCreationService
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AvatarCreationService.yaml
source_sha256: 8be8fc6c7812191145926b99f1b1db6f7a87ba558ee23fdfd3079287156ce863
member_sha256: 15004933a1a2ffea35b11237d337dffd33d2fbdac253046bc3388d4fe375076e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AvatarCreationService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AvatarCreationService.AvatarModerationCompleted — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AvatarCreationService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#avatarcreationservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AvatarCreationService.AvatarModerationCompleted(outfitId: int64, moderationStatus: ModerationStatus)
```

Fires when an in-experience-created avatar's moderation status has been
updated from pending.

Fires when an in-experience-created avatar's moderation status has been
updated from pending. This event provides a streamlined way to know when
an avatar created through
[PromptCreateAvatarAsync()](PromptCreateAvatarAsync%20-%20method.md)
has completed the moderation process and is ready for use in-experience.

Note that this event only fires for avatars created within the current
experience and will trigger when the [ModerationStatus](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ModerationStatus.md) changes from
[NotReviewed](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ModerationStatus.md) to any other status. The
event fires on the client only.
[GetOutfitDetailsAsync](../AvatarEditorService/GetOutfitDetailsAsync%20-%20method.md)
can be used on the server to verify the current moderation status if
needed.

### Deprecation notice

This event is deprecated. Use
[AvatarCreationService.AvatarOutfitModerationCompleted](AvatarOutfitModerationCompleted%20-%20event.md) instead; the
replacement event supports avatar outfits and other in-experience-created
outfit types.

### Parameters

**outfitId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The outfit ID of the avatar that has completed moderation.

**moderationStatus** — `ModerationStatus` — [ModerationStatus](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ModerationStatus.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The final [ModerationStatus](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ModerationStatus.md) result after moderation completion.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "DynamicGeneration"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AvatarCreationService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AvatarCreationService#AvatarModerationCompleted) · [Exact member record](../../../Records/Members/03eab901922c5733c039.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
