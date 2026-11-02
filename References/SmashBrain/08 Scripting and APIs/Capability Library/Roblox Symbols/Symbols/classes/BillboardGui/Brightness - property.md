---
title: BillboardGui.Brightness — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BillboardGui/properties/BillboardGui.Brightness
owner: BillboardGui
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BillboardGui.yaml
source_sha256: 290164a76e3434042cf921e23f1f54b7b0a82de4a085dee7734408e363e33d16
member_sha256: af293db0b5f3053416b4bf34efe6f7ffa5cf08ace61aa30d9732a7a533a3b1ee
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BillboardGui.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BillboardGui.Brightness — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BillboardGui.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#billboardgui) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [LayerCollector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LayerCollector.md).

### Declaration

```text
BillboardGui.Brightness: float
```

Determines the factor by which the [BillboardGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BillboardGui.md) container's light
is scaled when [LightInfluence](LightInfluence%20-%20property.md) is `0`.

This property determines the factor by which the [BillboardGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BillboardGui.md)
container's light is scaled when
[LightInfluence](LightInfluence%20-%20property.md) is `0`. By default,
this property is `1` and can be set to any number between `0` and `1000`.
By modifying this property, the apparent brightness of a
[BillboardGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BillboardGui.md) can be better matched to its environment. For
instance, a video billboard can be brightened inside a dark room by
increasing [Brightness](Brightness%20-%20property.md) to `10`.

Note that [Brightness](Brightness%20-%20property.md) is inaccessible in
Studio and has no effect when either
[LightInfluence](LightInfluence%20-%20property.md) is `1` or
[AlwaysOnTop](AlwaysOnTop%20-%20property.md) is `true`.

**Type:** `float`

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
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BillboardGui.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BillboardGui#Brightness) · [Exact member record](../../../Records/Members/75d2452f15afc9fd2b4f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
