---
title: MarkerCurve:InsertMarkerAtTime — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MarkerCurve/methods/MarkerCurve:InsertMarkerAtTime
owner: MarkerCurve
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MarkerCurve.yaml
source_sha256: 9216b6c58b2bedf6fcd770f61e8ceb76418dcff1de24a2337ecefb0b2a3beffa
member_sha256: 163fb11f253b3441799588e3150681fe076e6ee64063e79aa164bff27c1c340f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarkerCurve.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MarkerCurve:InsertMarkerAtTime — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MarkerCurve.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#markercurve) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MarkerCurve:InsertMarkerAtTime(time: float, marker: string) -> Array
```

Inserts a marker with the provided string value at the provided time.

Inserts a marker with the provided string value at the provided time. The
provided string cannot exceed 64 characters and must only contain
printable characters.

### Parameters

**time** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Time at which the marker should be added.

**marker** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

String value associated with this marker.

### Returns

**Result 1** — `Array`

A table containing a boolean and a number. The boolean is `true` if
the call adds a new marker and `false` if it modifies an existing
marker at the provided time. The number is the index of the added
marker.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Animation"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarkerCurve.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MarkerCurve#InsertMarkerAtTime) · [Exact member record](../../../Records/Members/6c746c9c5bad6365b85c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
