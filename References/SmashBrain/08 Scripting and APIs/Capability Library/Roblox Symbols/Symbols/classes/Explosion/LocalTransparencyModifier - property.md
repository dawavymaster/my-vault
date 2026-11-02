---
title: Explosion.LocalTransparencyModifier — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Explosion/properties/Explosion.LocalTransparencyModifier
owner: Explosion
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Explosion.yaml
source_sha256: 7dbfbf638c1d190e0fbc8de99092b9ab43a01ee379166d357df8c7110fa67b05
member_sha256: 57df6fdfaf5a97e6d6843dc4aa64eae2ef0f10596db61b3223f3560038aa1fff
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Explosion.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Explosion.LocalTransparencyModifier — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Explosion.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#explosion) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Explosion.LocalTransparencyModifier: float
```

A multiplier for the transparency of the [Explosion](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Explosion.md) visual effect
that is only visible to the local client.

A client-local multiplier for the transparency of the [Explosion](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Explosion.md)
visual effect. It does not replicate from client to server and is useful
when the explosion visual should appear differently for a specific client.

A value of `0`, the default, has no effect on the explosion's appearance,
while a value of `1` makes the visual effect completely invisible to the
local client. Values are clamped between `0` and `1`.

This property does not alter the explosion's physical or damaging effects.
To hide the visual effect for all clients while retaining force and
damage, set [Visible](Visible%20-%20property.md) to `false` instead.

**Type:** `float`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Hidden",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "AvatarBehavior"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Explosion.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Explosion#LocalTransparencyModifier) · [Exact member record](../../../Records/Members/b4215faf16a2cd8e9847.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
