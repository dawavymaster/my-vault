---
title: Color3.new — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Color3/constructors/Color3.new
owner: Color3
namespace: datatypes
kind: constructors
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Color3.yaml
source_sha256: 25c8e2c640732091ae21dc7aaec46c2e15a1b8b351c0d92eeb0c8b21ed4b1291
member_sha256: 53319d26d80618718c16a183547a49ba0546f92f93aedc4c32e24eaa75856939
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Color3.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Color3.new — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md) · [Owner symbol route](../../../Routes/Datatypes.md#color3) · [Symbol home](../../../INDEX.md)

### Declaration

```text
Color3.new(red: number = 0, green: number = 0, blue: number = 0)
```

Returns a [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md) with the given red, green, and blue values.

Returns a [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md) with the given red, green, and blue values.
The parameters should be within the range of 0 to 1.

```lua
local red = Color3.new(1, 0, 0)
local green = Color3.new(0, 1, 0)
local blue = Color3.new(0, 0, 1)
```

### Parameters

**red** — `number`

Default field: `0`.

The red component of the color, from 0 to 1.

**green** — `number`

Default field: `0`.

The green component of the color, from 0 to 1.

**blue** — `number`

Default field: `0`.

The blue component of the color, from 0 to 1.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Color3.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Color3#new) · [Exact member record](../../../Records/Members/89e2e20785e637808279.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
