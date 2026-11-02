---
title: Ray:Distance — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Ray/methods/Ray:Distance
owner: Ray
namespace: datatypes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Ray.yaml
source_sha256: f38e59f5e11d6486636737449289e5b4801c3770f7d11509c6d9d30282404e44
member_sha256: 4f26b388fc740dee04142ffe779f446b8a30a0aa400a6ec02d630f605cd95d02
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Ray.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Ray:Distance — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md) · [Owner symbol route](../../../Routes/Datatypes.md#ray) · [Symbol home](../../../INDEX.md)

### Declaration

```text
Ray:Distance(point: Vector3) -> number
```

Returns the distance between the given point and the closest point on the
[Ray](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md).

Returns the distance between the given point and the point on the ray
nearest to the given point ([Ray.ClosestPoint(point)](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md)).

### Parameters

**point** — `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The point in 3D space to measure distance from.

### Returns

**Result 1** — `number`

The shortest distance between the given point and the closest point on
the ray.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Ray.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Ray#Distance) · [Exact member record](../../../Records/Members/551523aa0791ea1da8e0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
