---
title: Rect.Max — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Rect/properties/Rect.Max
owner: Rect
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Rect.yaml
source_sha256: 7a8e30ff88b06e8f928b9f1a772fd89f1160cd00c9ecbcc54aab7ebfd137a2d5
member_sha256: 4261662311503fcaefb12441d6298031a1200e0a7ce692be0ed1bee86df53b0c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Rect.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Rect.Max — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Rect.md) · [Owner symbol route](../../../Routes/Datatypes.md#rect) · [Symbol home](../../../INDEX.md)

### Declaration

```text
Rect.Max: Vector2
```

The coordinates of the bottom-right corner.

The bottom-right corner of the rectangle as a [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md). When you
construct a [Rect](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Rect.md) with two positions, this property returns the
component-wise maximum of those positions regardless of the order they
were passed in. Defaults to `(0, 0)` for a [Rect](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Rect.md) created with no
arguments.

**Type:** `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Rect.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Rect#Max) · [Exact member record](../../../Records/Members/790c546d6c4d69611747.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
