---
title: AvatarCreationService:AutoSetupAvatarAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AvatarCreationService/methods/AvatarCreationService:AutoSetupAvatarAsync
owner: AvatarCreationService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AvatarCreationService.yaml
source_sha256: 8be8fc6c7812191145926b99f1b1db6f7a87ba558ee23fdfd3079287156ce863
member_sha256: 7a300f8008898ac622f63d437a24c058b9dea93c30bd180d2a3143e426c79b72
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AvatarCreationService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AvatarCreationService:AutoSetupAvatarAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AvatarCreationService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#avatarcreationservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AvatarCreationService:AutoSetupAvatarAsync(player: Player, autoSetupParams: Dictionary, progressCallback: Function?) -> string
```

Automatically sets up a custom [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md) and/or avatar accessories.

Automatically sets up a custom [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md) as an avatar asset. This
method returns a `string` generation ID which can be passed to
[LoadGeneratedAvatarAsync()](LoadGeneratedAvatarAsync%20-%20method.md)
to load the generated avatar and return a [HumanoidDescription](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HumanoidDescription.md) with
all the generated instances and properties. The load method can be called
on both the server and client, allowing the generated avatar to be loaded
in both places (on the client for previewing, and on the server for saving
the generated avatar to the player's inventory using
[PromptCreateAvatarAsync()](PromptCreateAvatarAsync%20-%20method.md)).

Auto-setup has specific model requirements and accepts certain
configurations of models. For more information, see
[Auto-setup requirements](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/avatar-setup/auto-setup-requirements.md).

**Note**: this API requires the `Enable Mesh / Image APIs` setting to be
turned on under Content Settings for your experience.

### Parameters

**player** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) that the avatar is being set up for.

**autoSetupParams** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A table containing the arguments. Type:
`type AutoSetupAccessory = { AccessoryType: Enum.AccessoryType, IsLayered: bool, Instance: Model, } type AutoSetupParams = { Body: Model?, Accessories: {AutoSetupAccessory}, }`

**progressCallback** — `Function?`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Optional callback function that will be invoked periodically with a
progressInfo table with the overall progress (from 0 to 1). Type:
`(progressInfo: { Progress: number }) -> ()`

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

A unique identifier for the generated avatar.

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
    "DynamicGeneration"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "AvatarCreationService-AutoSetupAvatarAsync"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AvatarCreationService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AvatarCreationService#AutoSetupAvatarAsync) · [Exact member record](../../../Records/Members/5371a1ee0e5697acaa90.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
