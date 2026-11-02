---
title: TeleportService:GetArrivingTeleportGui — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TeleportService/methods/TeleportService:GetArrivingTeleportGui
owner: TeleportService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TeleportService.yaml
source_sha256: fdacac99effcc96d2b524aa9a7773827b4bdc64caa3255dcfd380d004f44eb97
member_sha256: d197c8efa941b00a7a2324e4eccadeb236b2adea38b777e2600e5fbfd65bf747
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TeleportService:GetArrivingTeleportGui — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TeleportService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#teleportservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TeleportService:GetArrivingTeleportGui() -> Instance
```

Returns the _customLoadingScreen_ the
[LocalPlayer](../Players/LocalPlayer%20-%20property.md) arrived into the place with.

This function returns the _customLoadingScreen_ the
[LocalPlayer](../Players/LocalPlayer%20-%20property.md) arrived into the place with.

Note, the _customLoadingScreen_ will not be used if the destination place
is in a different game.

#### Loading Screen

During a teleport, while the destination place is loading, the
_customLoadingScreen_ is parented to the [CoreGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CoreGui.md). Once the place
has loaded the [loading screen](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md) is
[parented](../Instance/Parent%20-%20property.md) to _nil_.

If you wish to preserve the _customLoadingScreen_ and perform your own
transitions, you will need to parent it to the local player's
[PlayerGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PlayerGui.md). For an example of this, see the code sample below.

#### Studio Limitation

Note that this service does not work during playtesting in Roblox Studio;
to test aspects of your experience using it, you must publish the
experience and play it in the Roblox application.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Instance`

The _customLoadingScreen_ the [LocalPlayer](../Players/LocalPlayer%20-%20property.md)
arrived into the place with.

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
  "handling-a-teleport-loading-gui"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TeleportService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TeleportService#GetArrivingTeleportGui) · [Exact member record](../../../Records/Members/b041cff25cc97caf6aa2.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
