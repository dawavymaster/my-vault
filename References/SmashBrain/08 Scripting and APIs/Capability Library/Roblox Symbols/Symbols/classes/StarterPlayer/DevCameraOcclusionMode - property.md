---
title: StarterPlayer.DevCameraOcclusionMode — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StarterPlayer/properties/StarterPlayer.DevCameraOcclusionMode
owner: StarterPlayer
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StarterPlayer.yaml
source_sha256: cf10175de35b815f3db69b18618dadc40e24d5ee8c4c7880dc7d6d06c043273a
member_sha256: aa5643178d26d23b27a62001fc59fafa231ced270a60c1dd0bd7fcd72a7d4267
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterPlayer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StarterPlayer.DevCameraOcclusionMode — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StarterPlayer.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#starterplayer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StarterPlayer.DevCameraOcclusionMode: DevCameraOcclusionMode
```

Sets how the default camera handles objects between the camera and the
player.

Defines how the default camera scripts handle objects between the camera
and the camera subject. Applies to all players as they join the experience
and can't be changed for individual players.

The default value is [Zoom](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DevCameraOcclusionMode.md) (0). See
[DevCameraOcclusionMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DevCameraOcclusionMode.md) for a list of available modes.

**Type:** `DevCameraOcclusionMode` — [DevCameraOcclusionMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DevCameraOcclusionMode.md)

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
  "category": "Camera",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Players"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterPlayer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer#DevCameraOcclusionMode) · [Exact member record](../../../Records/Members/09c97dce5f408a9bd913.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
