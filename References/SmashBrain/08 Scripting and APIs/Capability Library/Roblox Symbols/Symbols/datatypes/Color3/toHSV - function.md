---
title: Color3.toHSV — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Color3/functions/Color3.toHSV
owner: Color3
namespace: datatypes
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Color3.yaml
source_sha256: 25c8e2c640732091ae21dc7aaec46c2e15a1b8b351c0d92eeb0c8b21ed4b1291
member_sha256: e52514b45f719ba7c1258cbe583a5b68e6957f170eb2371abf8387b66713025d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Color3.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Color3.toHSV — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md) · [Owner symbol route](../../../Routes/Datatypes.md#color3) · [Symbol home](../../../INDEX.md)

### Declaration

```text
Color3.toHSV(color: Color3) -> number, number, number
```

Returns the hue, saturation, and value of a [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md).

Returns the hue, saturation, and value of a [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md). This
function is the inverse operation of the [Color3.fromHSV()](fromHSV%20-%20constructor.md)
constructor.

### Deprecation notice

This function is functionally equivalent to [Color3:ToHSV()](ToHSV%20-%20method.md).

### Parameters

**color** — `Color3` — [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The Color3 to convert to HSV.

### Returns

**Result 1** — `number`

**Result 2** — `number`

**Result 3** — `number`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Color3.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Color3#toHSV) · [Exact member record](../../../Records/Members/c8e484da41c09a6a97cb.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
