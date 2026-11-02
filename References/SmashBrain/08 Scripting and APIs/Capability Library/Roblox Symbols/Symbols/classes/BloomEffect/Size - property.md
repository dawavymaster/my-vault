---
title: BloomEffect.Size — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BloomEffect/properties/BloomEffect.Size
owner: BloomEffect
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BloomEffect.yaml
source_sha256: bfe23d9f049240edfffc94329b3951f921377efc554da38381b6eaf6fe499270
member_sha256: 6f2c4f98958c04d859d3cc74e1b30e536b3f4d25bec6f84b208160da61ebe1b3
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BloomEffect.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BloomEffect.Size — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BloomEffect.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#bloomeffect) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [PostEffect](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PostEffect.md).

### Declaration

```text
BloomEffect.Size: float
```

Determines the radius of the bloom in pixels.

Size determines the radius of the bloom effect in pixels in a similar
manner to [BlurEffect.Size](../BlurEffect/Size%20-%20property.md). Larger values create a wider bloom
effect, and a value of 0 will disable the bleed (but not the color
adjustment).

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
  "category": "State",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Environment"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BloomEffect.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BloomEffect#Size) · [Exact member record](../../../Records/Members/f4d7fec77054089a947a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
