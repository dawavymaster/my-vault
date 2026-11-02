---
title: Beam.TextureSpeed — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Beam/properties/Beam.TextureSpeed
owner: Beam
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Beam.yaml
source_sha256: 03ce2fcd3a4333a6cc0163551f9cfed3b4a4b51d66721d88c79e3416ce066296
member_sha256: 92fc03ffd8ecda07cca7b34e4f8908bd8fa8911aba60f8f6108e24dc5c9191b7
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Beam.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Beam.TextureSpeed — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Beam.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#beam) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Beam.TextureSpeed: float
```

Determines the speed at which the [Texture](Texture%20-%20property.md) image moves
along the beam.

Sets the number of texture cycles per second at which the
[Texture](Texture%20-%20property.md) image moves along the beam, where one cycle
is a full traversal of the texture's UV range. When this property is a
positive value, the beam's texture will move from
[Attachment0](Attachment0%20-%20property.md) to
[Attachment1](Attachment1%20-%20property.md). This direction can be inverted by
setting this property to a negative number. The default value is `1`.

How far one cycle travels along the beam in studs depends on
[TextureMode](TextureMode%20-%20property.md) and
[TextureLength](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Beam.md).

#### Examples

- `-2` — Texture scrolls from [Attachment1](Attachment1%20-%20property.md) toward
  [Attachment0](Attachment0%20-%20property.md), completing two cycles per second.
- `0` — Texture is static.
- `1` — Texture scrolls from [Attachment0](Attachment0%20-%20property.md) toward
  [Attachment1](Attachment1%20-%20property.md), completing one cycle per second
  (default).
- `2` — Texture scrolls from [Attachment0](Attachment0%20-%20property.md) toward
  [Attachment1](Attachment1%20-%20property.md), completing two cycles per second.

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
  "category": "Appearance",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Beam.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Beam#TextureSpeed) · [Exact member record](../../../Records/Members/592db4d9aadba7f18770.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
