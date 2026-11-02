---
title: GuiService:InspectPlayerFromHumanoidDescription — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GuiService/methods/GuiService:InspectPlayerFromHumanoidDescription
owner: GuiService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GuiService.yaml
source_sha256: 581011d8695bc9b8bc85908f82313432abd58504462bbe128b41b7efac77269e
member_sha256: ffd1286265e8676eecd78f2af56cdb611ff4acb1b66d81f4ebc703f4bc92ad7e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GuiService:InspectPlayerFromHumanoidDescription — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#guiservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GuiService:InspectPlayerFromHumanoidDescription(humanoidDescription: Instance, name: string) -> ()
```

Allows the avatar inspection menu to appear showing the assets listed in a
[HumanoidDescription](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HumanoidDescription.md) object.

This method allows the
[Avatar Inspect Menu](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/players/avatar-inspect-menu.md) to appear
showing the assets listed in a [HumanoidDescription](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HumanoidDescription.md) object. This
allows further customization with what is shown in the inspection menu
when players inspect other players in your experience.

See also
[InspectPlayerFromUserId()](InspectPlayerFromUserId%20-%20method.md)
which allows the avatar inspection menu to appear showing the user that
has the given [UserId](../Player/UserId%20-%20property.md).

### Parameters

**humanoidDescription** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A [HumanoidDescription](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HumanoidDescription.md) object that contains the assets to show
in the inspection menu.

**name** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The name of the player being inspected to show in the menu.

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
    "UI",
    "AvatarAppearance"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "opening-an-inspect-menu-with-a-humanoiddescription"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GuiService#InspectPlayerFromHumanoidDescription) · [Exact member record](../../../Records/Members/d88700568be0f9304213.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
