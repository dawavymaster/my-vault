---
title: RaycastParams.Margin — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/RaycastParams/properties/RaycastParams.Margin
owner: RaycastParams
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/RaycastParams.yaml
source_sha256: a4a683b8851e167877972d29ffcc1a662d0175ed2bad3edbc87efd82261a18a0
member_sha256: 9a2f7359ec61e3bb3153eda88940c647eecaa32cf75f19f59ab036888a47d818
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RaycastParams.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RaycastParams.Margin — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RaycastParams.md) · [Owner symbol route](../../../Routes/Datatypes.md#raycastparams) · [Symbol home](../../../INDEX.md)

### Declaration

```text
RaycastParams.Margin: number
```

Expands the cast shape uniformly in every direction.

Expands the cast shape uniformly in every direction. Must be finite and
greater than or equal to `0`. Defaults to `0`.

`Margin` applies to [WorldRoot:Shapecast()](../../classes/WorldRoot/Shapecast%20-%20method.md),
[WorldRoot:Blockcast()](../../classes/WorldRoot/Blockcast%20-%20method.md), [WorldRoot:Spherecast()](../../classes/WorldRoot/Spherecast%20-%20method.md) and
[WorldRoot:Raycast()](../../classes/WorldRoot/Raycast%20-%20method.md). The expanded shape is what the maximum-size
limit is checked against, so a large `Margin` can make an otherwise valid
cast throw.

Setting a non-zero `Margin` on a [WorldRoot:Raycast()](../../classes/WorldRoot/Raycast%20-%20method.md) makes the
operation behave as a sphere cast of that radius.

**Type:** `number`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "default": null,
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RaycastParams.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams#Margin) · [Exact member record](../../../Records/Members/2446e745817a886a93e9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
