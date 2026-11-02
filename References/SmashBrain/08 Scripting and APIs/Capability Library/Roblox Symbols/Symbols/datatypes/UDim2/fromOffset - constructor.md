---
title: UDim2.fromOffset — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/UDim2/constructors/UDim2.fromOffset
owner: UDim2
namespace: datatypes
kind: constructors
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/UDim2.yaml
source_sha256: 9ff6b95106a281360b35b1ac2092eabb6a19498c6ae2c759df175c726eac3273
member_sha256: d6b22e7ac899c3465988bf64801c594b6234ced720eb47c88a6fa66650e8a674
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/UDim2.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UDim2.fromOffset — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md) · [Owner symbol route](../../../Routes/Datatypes.md#udim2) · [Symbol home](../../../INDEX.md)

### Declaration

```text
UDim2.fromOffset(xOffset: number = 0, yOffset: number = 0)
```

Returns a new [UDim2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md) with the given offset components and no
scaling.

Returns a new [UDim2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md) with the given offset coordinates and no
scaling. Equivalent to:

```lua
local xOffset, yOffset = 100, 50
print(UDim2.fromOffset(xOffset, yOffset) == UDim2.new(0, xOffset, 0, yOffset)) --> true
```

### Parameters

**xOffset** — `number`

Default field: `0`.

The absolute logical pixel offset for the horizontal (**X**) axis.

**yOffset** — `number`

Default field: `0`.

The absolute logical pixel offset for the vertical (**Y**) axis.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/UDim2.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/UDim2#fromOffset) · [Exact member record](../../../Records/Members/1b943274bcde85dc3719.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
