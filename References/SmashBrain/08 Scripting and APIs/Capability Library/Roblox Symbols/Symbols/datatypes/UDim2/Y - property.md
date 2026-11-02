---
title: UDim2.Y — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/UDim2/properties/UDim2.Y
owner: UDim2
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/UDim2.yaml
source_sha256: 9ff6b95106a281360b35b1ac2092eabb6a19498c6ae2c759df175c726eac3273
member_sha256: 0aa27b3cbd93d25de4ae31251f9744e92f2db51150be100daf80faf23c93a067
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/UDim2.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UDim2.Y — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md) · [Owner symbol route](../../../Routes/Datatypes.md#udim2) · [Symbol home](../../../INDEX.md)

### Declaration

```text
UDim2.Y: UDim
```

The **Y** dimension scale and offset of the [UDim2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md).

The [UDim](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim.md) component for the vertical axis. The returned
[UDim](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim.md) has a `.Scale` (relative fraction) and `.Offset` (absolute
logical pixels). This property is equivalent to [UDim2.Height](Height%20-%20property.md).

```lua
local pos = UDim2.new(0.5, 10, 1, 0)
print(pos.Y.Scale)   -- 1
print(pos.Y.Offset)  -- 0
```

**Type:** `UDim` — [UDim](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/UDim2.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/UDim2#Y) · [Exact member record](../../../Records/Members/4d8722f7c248e8938ed3.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
