---
title: WrapLayer.AutoSkin — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/WrapLayer/properties/WrapLayer.AutoSkin
owner: WrapLayer
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/WrapLayer.yaml
source_sha256: e66fcfd6fbac17ffe2d0af4569f230cc2552e991ea1c2443b38785e60f9504e2
member_sha256: 1a45e70af441ded86a20290e30082f3eef809ddf3c84c4ca288694eca8fa052d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WrapLayer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# WrapLayer.AutoSkin — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapLayer.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#wraplayer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [BaseWrap](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BaseWrap.md).

### Declaration

```text
WrapLayer.AutoSkin: WrapLayerAutoSkin
```

Determines whether this WrapLayer automatically transfers skinning data
from the underlying body mesh to the clothing mesh.

Determines whether this WrapLayer automatically transfers skinning data
from the underlying body mesh to the clothing mesh. When set to
[EnabledOverride](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/WrapLayerAutoSkin.md), skinning is
applied regardless of whether the clothing mesh already has skinning data.
When set to [EnabledPreserve](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/WrapLayerAutoSkin.md),
skinning is only applied if the mesh does not already have skinning data.

This property requires [StarterPlayer.LoadCharacterLayeredClothing](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StarterPlayer.md)
to be set to `Enabled` (or `Default`) in order to function. When layered
clothing is disabled, the auto-skinning pipeline does not run and this
property has no effect.

For more information, see
[Automatic Skinning Transfer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/avatar/automatic-skinning-transfer.md).

**Type:** `WrapLayerAutoSkin` — [WrapLayerAutoSkin](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/WrapLayerAutoSkin.md)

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
  "category": "Behavior",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "AvatarAppearance"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WrapLayer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/WrapLayer#AutoSkin) · [Exact member record](../../../Records/Members/82f14aa1b1d34cc5a1b5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
