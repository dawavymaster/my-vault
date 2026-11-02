---
title: Rect.Height — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Rect/properties/Rect.Height
owner: Rect
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Rect.yaml
source_sha256: 7a8e30ff88b06e8f928b9f1a772fd89f1160cd00c9ecbcc54aab7ebfd137a2d5
member_sha256: 86bc4a2b776fff342d948657c9e40735bb189fe8fd4dc2b12cfb7fd60a7fbf41
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Rect.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Rect.Height — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Rect.md) · [Owner symbol route](../../../Routes/Datatypes.md#rect) · [Symbol home](../../../INDEX.md)

### Declaration

```text
Rect.Height: number
```

The height of the **Rect**.

The vertical span of the rectangle, equal to `Max.Y - Min.Y`. This value
is always non-negative because the constructor normalizes the input
coordinates so that [Min](Min%20-%20property.md) is component-wise less than or
equal to [Max](Max%20-%20property.md). Defaults to `0` for a [Rect](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Rect.md)
created with no arguments.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Rect.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Rect#Height) · [Exact member record](../../../Records/Members/ff03cdbbf7a050225ed8.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
