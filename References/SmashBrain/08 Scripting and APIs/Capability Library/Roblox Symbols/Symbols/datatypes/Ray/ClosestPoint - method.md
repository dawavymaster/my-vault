---
title: Ray:ClosestPoint — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Ray/methods/Ray:ClosestPoint
owner: Ray
namespace: datatypes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Ray.yaml
source_sha256: f38e59f5e11d6486636737449289e5b4801c3770f7d11509c6d9d30282404e44
member_sha256: c72b1ae316e94996272e29398d6e7422989d3db42db36bc425d8cb201f2e7909
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Ray.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Ray:ClosestPoint — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md) · [Owner symbol route](../../../Routes/Datatypes.md#ray) · [Symbol home](../../../INDEX.md)

### Declaration

```text
Ray:ClosestPoint(point: Vector3) -> Vector3
```

Returns a [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) projected onto the ray so that it is within
the [Ray](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md) line of sight.

Returns a [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) projected onto the ray so that it is within
the [Ray](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md) line of sight.

**Note:** the [Ray](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Ray.md) **must** be a unit ray for this method to
behave as expected!

### Parameters

**point** — `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The point in 3D space to project onto the ray.

### Returns

**Result 1** — `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

The point on the ray closest to the given point, or the ray origin if
the projection falls behind it.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Ray.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Ray#ClosestPoint) · [Exact member record](../../../Records/Members/1404f1cf80a112244b5b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
