---
title: PlayerScripts:RegisterTouchMovementMode — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PlayerScripts/methods/PlayerScripts:RegisterTouchMovementMode
owner: PlayerScripts
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PlayerScripts.yaml
source_sha256: 08b37908721a1a699ad704da197e613a9f0b2393473e59b066c7b8b08f5542c9
member_sha256: 56c1923a8ce6eb01c714ef9e1620035306770dc5b60b1392629ec52397bddf07
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerScripts.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PlayerScripts:RegisterTouchMovementMode — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PlayerScripts.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#playerscripts) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PlayerScripts:RegisterTouchMovementMode(movementMode: TouchMovementMode) -> ()
```

Registers that a touch movement mode is available to be selected from the
game menu.

Adds `movementMode` to the set of [TouchMovementMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TouchMovementMode.md) options a
player can select in the in-experience settings menu on touch devices. A
new [PlayerScripts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PlayerScripts.md) instance is pre-populated with the default touch
movement modes ([TouchMovementMode.Default](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TouchMovementMode.md),
[TouchMovementMode.Thumbstick](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TouchMovementMode.md), [TouchMovementMode.ClickToMove](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TouchMovementMode.md),
and [TouchMovementMode.DynamicThumbstick](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TouchMovementMode.md)); the first call to this
method clears that default set so that only the modes you explicitly
register are offered, and each later call adds one more. Registering a
mode notifies the settings menu so its list of movement options updates.

### Parameters

**movementMode** — `TouchMovementMode` — [TouchMovementMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TouchMovementMode.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [TouchMovementMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TouchMovementMode.md) to add to the selectable options in the
settings menu.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerScripts.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PlayerScripts#RegisterTouchMovementMode) · [Exact member record](../../../Records/Members/1c6aea090de0fc9d2a51.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
