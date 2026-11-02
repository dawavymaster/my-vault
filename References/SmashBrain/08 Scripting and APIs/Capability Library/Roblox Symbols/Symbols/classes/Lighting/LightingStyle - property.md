---
title: Lighting.LightingStyle — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Lighting/properties/Lighting.LightingStyle
owner: Lighting
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Lighting.yaml
source_sha256: cfb69e7518308d9da487d301f44decff24024501a16e5517006248df6a6a3378
member_sha256: fdbdd0fd273ede5adbb9eda037f756db60dd41d15597c12c8e0cdbe0280be591
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Lighting.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Lighting.LightingStyle — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Lighting.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#lighting) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Lighting.LightingStyle: LightingStyle
```

The artistic intent behind lighting in the experience.

`LightingStyle` indicates the artistic intent behind lighting in the
experience, as an [LightingStyle](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/LightingStyle.md) option. [LightingStyle.Soft](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/LightingStyle.md)
is the stylized look; [LightingStyle.Realistic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/LightingStyle.md) is the naturalistic
look. The actual shadowing path also depends on
[PrioritizeLightingQuality](PrioritizeLightingQuality%20-%20property.md) (for
example, Soft with that property enabled uses shadow maps rather than
voxel lighting).

**Type:** `LightingStyle` — [LightingStyle](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/LightingStyle.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Lighting.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Lighting#LightingStyle) · [Exact member record](../../../Records/Members/b3167ee88f5991872ef2.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
