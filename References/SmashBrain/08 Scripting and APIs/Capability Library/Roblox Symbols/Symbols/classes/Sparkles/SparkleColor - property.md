---
title: Sparkles.SparkleColor — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Sparkles/properties/Sparkles.SparkleColor
owner: Sparkles
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Sparkles.yaml
source_sha256: d3e3160a778513bded323aaf3a83c2691caddc99659f587533e39cbf6b9a0ba1
member_sha256: 207ff91cc1ad568e96b4374db1c16ae7b1b2a0b4b081aea25aaf7c2845af93b4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Sparkles.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Sparkles.SparkleColor — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sparkles.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#sparkles) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Sparkles.SparkleColor: Color3
```

Determines the color of the sparkle particles.

This property functions identically to [Sparkles.Color](Color%20-%20property.md).

The SparkleColor property determines the color of all the particles emit
by a [Sparkles](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sparkles.md) object (both existing and future particles). It
behaves similarly to [ParticleEmitter.Color](../ParticleEmitter/Color%20-%20property.md), except that it is only
one color and not a [ColorSequence](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ColorSequence.md). Sparkles have a natural
color sequence applied which is most apparent when this property is set to
white; sparkles very faintly animate between a subtle green and red.

It should be noted that sparkles have a partial
[ParticleEmitter.LightEmission](../ParticleEmitter/LightEmission%20-%20property.md) effect, so dark colors tend to
render more transparent and white colors look very bright.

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
  "Give-Sparkles"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Sparkles.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Sparkles#SparkleColor) · [Exact member record](../../../Records/Members/52799d6e6905e3fef187.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
