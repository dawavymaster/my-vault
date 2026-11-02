---
title: PlayerScripts:RegisterTouchCameraMovementMode — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PlayerScripts/methods/PlayerScripts:RegisterTouchCameraMovementMode
owner: PlayerScripts
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PlayerScripts.yaml
source_sha256: 08b37908721a1a699ad704da197e613a9f0b2393473e59b066c7b8b08f5542c9
member_sha256: 407c306e3952df3de126dc8e6eb928ccf26ab2b73cce1b4c47f12af46e3aa52b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerScripts.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PlayerScripts:RegisterTouchCameraMovementMode — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PlayerScripts.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#playerscripts) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PlayerScripts:RegisterTouchCameraMovementMode(cameraMovementMode: TouchCameraMovementMode) -> ()
```

Registers that a touch camera movement mode is available to be selected
from the game menu.

Adds `cameraMovementMode` to the set of [TouchCameraMovementMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TouchCameraMovementMode.md)
options a player can select in the in-experience settings menu on touch
devices. A new [PlayerScripts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PlayerScripts.md) instance is pre-populated with the
default touch camera modes ([TouchCameraMovementMode.Default](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TouchCameraMovementMode.md),
[TouchCameraMovementMode.Classic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TouchCameraMovementMode.md), and
[TouchCameraMovementMode.Follow](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TouchCameraMovementMode.md)); the first call to this method
clears that default set so that only the modes you explicitly register are
offered, and each later call adds one more. Registering a mode notifies
the settings menu so its list of camera options updates.

### Parameters

**cameraMovementMode** — `TouchCameraMovementMode` — [TouchCameraMovementMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TouchCameraMovementMode.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [TouchCameraMovementMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TouchCameraMovementMode.md) to add to the selectable options in
the settings menu.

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
    "Input",
    "Players"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerScripts.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PlayerScripts#RegisterTouchCameraMovementMode) · [Exact member record](../../../Records/Members/b88712086cd85aa974de.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
