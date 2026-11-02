---
title: ValueCurve:SetKeys — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ValueCurve/methods/ValueCurve:SetKeys
owner: ValueCurve
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ValueCurve.yaml
source_sha256: e55d88483d95d3d9af92172c5c6fec3beb73271e57f286bce15bce1974b4253b
member_sha256: a78e9a453490c1e07364200b65076efce7e8c835eac4e895227bf6c4da193713
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ValueCurve.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ValueCurve:SetKeys — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ValueCurve.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#valuecurve) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ValueCurve:SetKeys(keys: Array) -> int
```

Resets this curve's keys using the [ValueCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ValueCurveKey.md) array passed
as an argument.

Resets this curve's keys using the [ValueCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ValueCurveKey.md) array passed
as an argument. Keys in the `keys` array are sorted in ascending time
order before insertion, and keys at duplicated times are removed in a
stable manner.

Returns the number of keys actually inserted. Keys previously stored in
this curve are removed before the keys passed as arguments are added.

The keys must all contain values of the same type. And that type must
match any existing keys. Otherwise a message is printed, the keys are not
added, and `0` is returned.

### Parameters

**keys** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Array of [ValueCurveKeys](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ValueCurveKey.md).

### Returns

**Result 1** — `int`

Number of keys inserted.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ValueCurve.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ValueCurve#SetKeys) · [Exact member record](../../../Records/Members/458d1afaf6844629315b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
