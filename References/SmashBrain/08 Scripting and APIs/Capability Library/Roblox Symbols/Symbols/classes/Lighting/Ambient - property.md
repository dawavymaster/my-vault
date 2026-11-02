---
title: Lighting.Ambient — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Lighting/properties/Lighting.Ambient
owner: Lighting
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Lighting.yaml
source_sha256: cfb69e7518308d9da487d301f44decff24024501a16e5517006248df6a6a3378
member_sha256: 8b1e3694dea3da4581c32d23928a25244b90082de3e70f8e3f449c60f517031d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Lighting.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Lighting.Ambient — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Lighting.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#lighting) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Lighting.Ambient: Color3
```

The lighting hue applied to areas that are occluded from the sky, such as
indoor areas.

`Ambient` is the lighting hue applied to areas that are occluded from the
sky, such as indoor areas.

`Ambient` defaults to `[0, 0, 0]` (black). As long as the red, green, and
blue channels of this property do not exceed the corresponding channels in
[OutdoorAmbient](OutdoorAmbient%20-%20property.md), the change in hue will be
reserved for areas occluded from the sun/moon.

Note that when [GlobalShadows](GlobalShadows%20-%20property.md) is disabled,
there is no distinction between areas occluded from the sky and
non‑occluded areas. In this case,
[OutdoorAmbient](OutdoorAmbient%20-%20property.md) will be ignored and the hue
from the `Ambient` property will be applied everywhere.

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
  "category": "Appearance",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Lighting.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Lighting#Ambient) · [Exact member record](../../../Records/Members/f55548d690eeebff88ea.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
