---
title: TeleportService:SetTeleportGui — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TeleportService/methods/TeleportService:SetTeleportGui
owner: TeleportService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TeleportService.yaml
source_sha256: fdacac99effcc96d2b524aa9a7773827b4bdc64caa3255dcfd380d004f44eb97
member_sha256: 72db10f31ad88a40abcc147dd6b336721d47751e8e879600d42ec10db205c562
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TeleportService:SetTeleportGui — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TeleportService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#teleportservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TeleportService:SetTeleportGui(gui: Instance) -> ()
```

Sets the custom [teleport GUI](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md) that will be shown to the
local user during teleportation, prior to the teleport being invoked.

This function sets the custom [teleport GUI](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md) that will be
shown to the local user during teleportation, prior to the teleport being
invoked.

Note, the [teleport GUI](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md) will not be used if the
destination place is in a different game. It will also not persist across
multiple teleports and will need to be set prior to each one.

This function should only be used on the client. If the teleportation
function is called from the server (as is the case with
[TeleportService:TeleportAsync()](TeleportAsync%20-%20method.md)) then this function should be
called on the client prior to this. One way of doing this is listening to
a [RemoteEvent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RemoteEvent.md) that fires several seconds before teleportation.

#### Loading screen

During a teleport, while the destination place is loading, the
_customLoadingScreen_ is parented to the [CoreGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CoreGui.md). Once the place
has loaded the [loading screen](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md) is
[parented](../Instance/Parent%20-%20property.md) to _nil_.

This [ScreenGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md) can be fetched at the destination place using
[TeleportService:GetArrivingTeleportGui()](GetArrivingTeleportGui%20-%20method.md), allowing you to parent
it to the [PlayerGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PlayerGui.md) and perform your own transitions.

You are advised to also [parent](../Instance/Parent%20-%20property.md) the
[ScreenGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md) to the [PlayerGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PlayerGui.md) in the start place while the
teleport is initiating.

#### External references

The teleport GUI and all of its descendants are carried to the destination
place, but any property that references an [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) **outside**
the GUI's own tree is cleared during the teleport. For example, a
[Sound](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) inside the GUI whose [SoundGroup](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md)
points to a [SoundGroup](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SoundGroup.md) under [SoundService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SoundService.md) will arrive with
that reference set to `nil`, because the target lives outside the GUI and
cannot safely cross the boundary between servers.

References that point to other instances **within** the GUI tree are
preserved. If your loading screen depends on an external instance,
recreate that instance inside the GUI tree.

#### Studio Limitation

Note that this service does not work during playtesting in Roblox Studio;
to test aspects of your experience using it, you must publish the
experience and play it in the Roblox application.

### Parameters

**gui** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The loading [ScreenGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md) that is to be displayed during
teleportation.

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
    "Teleport"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "teleporting-the-local-player"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TeleportService#SetTeleportGui) · [Exact member record](../../../Records/Members/e1fccad19f654788f10f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
