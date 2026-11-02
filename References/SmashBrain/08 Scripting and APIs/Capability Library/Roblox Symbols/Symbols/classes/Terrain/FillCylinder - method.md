---
title: Terrain:FillCylinder — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Terrain/methods/Terrain:FillCylinder
owner: Terrain
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Terrain.yaml
source_sha256: 0ba0204989857705ff6955de82b2754f028903173ed42df3f1f5089db7459f77
member_sha256: 951485499a99348c2a661fbe710dc65403019e4a4e62ff198e56567738ec29ab
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Terrain.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Terrain:FillCylinder — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Terrain.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#terrain) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md).

### Declaration

```text
Terrain:FillCylinder(cframe: CFrame, height: float, radius: float, material: Material) -> ()
```

Fills a cylinder of smooth terrain in a given space.

Fills a cylinder of smooth terrain in a given space. The space is defined
using a [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md), height, and radius.

### Parameters

**cframe** — `CFrame` — [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The position and orientation of the terrain cylinder.

**height** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The height in studs of the terrain cylinder.

**radius** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The radius in studs of the terrain cylinder.

**material** — `Material` — [Material](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Material.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Material](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Material.md) of the terrain cylinder.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Environment"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Terrain.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Terrain#FillCylinder) · [Exact member record](../../../Records/Members/5bdff94b738e13690682.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
