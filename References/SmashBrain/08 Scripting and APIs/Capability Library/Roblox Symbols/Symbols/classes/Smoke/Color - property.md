---
title: Smoke.Color — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Smoke/properties/Smoke.Color
owner: Smoke
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Smoke.yaml
source_sha256: 21816e30108a250581646e7a9740929d957cb9f68ff63e8473a6bfcc7e5d9cc1
member_sha256: 754846fa34680939d817537d5059aece7564aa5bfb8aca59b67a3464f1453654
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Smoke.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Smoke.Color — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Smoke.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#smoke) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Smoke.Color: Color3
```

Determines the color of the smoke particles.

The Color property determines the color of all the particles emit by a
[Smoke](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Smoke.md) object (both existing and future particles). It behaves
similarly to [ParticleEmitter.Color](../ParticleEmitter/Color%20-%20property.md), except that it is only one
color and not a [ColorSequence](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ColorSequence.md). A color of white with some
[Smoke.Opacity](Opacity%20-%20property.md) makes for a nice fog effect, and a very opaque black
color can compliment a [Fire](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Fire.md) object nicely.

**Type:** `Color3` — [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md)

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
    "Basic"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Add-Smoke-to-Fire"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Smoke.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Smoke#Color) · [Exact member record](../../../Records/Members/c7a846e152d8b98bc238.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
