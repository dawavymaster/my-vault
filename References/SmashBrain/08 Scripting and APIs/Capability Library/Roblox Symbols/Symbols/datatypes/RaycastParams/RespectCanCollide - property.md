---
title: RaycastParams.RespectCanCollide — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/RaycastParams/properties/RaycastParams.RespectCanCollide
owner: RaycastParams
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/RaycastParams.yaml
source_sha256: a4a683b8851e167877972d29ffcc1a662d0175ed2bad3edbc87efd82261a18a0
member_sha256: b5c2a25c14546d139f6bcd3d2fc1a1f59d2d0032d55bbcf6f929ddbd9810f358
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RaycastParams.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RaycastParams.RespectCanCollide — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RaycastParams.md) · [Owner symbol route](../../../Routes/Datatypes.md#raycastparams) · [Symbol home](../../../INDEX.md)

### Declaration

```text
RaycastParams.RespectCanCollide: bool
```

Determines whether the raycast operation considers a part's
[CanCollide](../../classes/BasePart/CanCollide%20-%20property.md) property value over its
[CanQuery](../../classes/BasePart/CanQuery%20-%20property.md) value.

This property, if `true`, makes the raycast operation use an intersected
part's [CanCollide](../../classes/BasePart/CanCollide%20-%20property.md) value in favor of its
[CanQuery](../../classes/BasePart/CanQuery%20-%20property.md) value when determining whether that
part is included in the [RaycastResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RaycastResult.md).

**Type:** `bool`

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RaycastParams.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams#RespectCanCollide) · [Exact member record](../../../Records/Members/6a06c1906e53a3180491.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
