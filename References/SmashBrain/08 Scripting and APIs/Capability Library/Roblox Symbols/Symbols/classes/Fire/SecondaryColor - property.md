---
title: Fire.SecondaryColor — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Fire/properties/Fire.SecondaryColor
owner: Fire
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Fire.yaml
source_sha256: 2ffcbaf0a161a1c6d6910bca290eb76c5876830a7edd850223d19472be0bb4c3
member_sha256: 99efbf927ec9d58389ccc1115621100e2b841ed77a478b6844e2ebfc4794c61e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Fire.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Fire.SecondaryColor — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Fire.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#fire) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Fire.SecondaryColor: Color3
```

Determines the color of the of the secondary (inner) flame particles.

This property determines the color of the smaller particles emitted by a
[Fire](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Fire.md) object. It is essentially the color of the inner portion of
the flame.

Note that the inner particles use a [ParticleEmitter.LightEmission](../ParticleEmitter/LightEmission%20-%20property.md)
of `1`, so darker colors will instead cause the particles to appear
transparent, and black will stop rendering inner particles altogether.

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

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Fire.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Fire#SecondaryColor) · [Exact member record](../../../Records/Members/c0b7697d67252b426b8c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
