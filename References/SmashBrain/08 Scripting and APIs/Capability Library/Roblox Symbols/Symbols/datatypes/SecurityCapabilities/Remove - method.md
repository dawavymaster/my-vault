---
title: SecurityCapabilities:Remove — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/SecurityCapabilities/methods/SecurityCapabilities:Remove
owner: SecurityCapabilities
namespace: datatypes
kind: methods
overloads: 2
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/SecurityCapabilities.yaml
source_sha256: 3803ba0c2505c81f146af9ba8510e0d619f2e2aa4614fb8022ad59e52bb8f23a
member_sha256: efea712ded183627e984a01db3b271a450f9e0cb7d8d5d0f6f919ad31084989b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/SecurityCapabilities.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SecurityCapabilities:Remove — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SecurityCapabilities.md) · [Owner symbol route](../../../Routes/Datatypes.md#securitycapabilities) · [Symbol home](../../../INDEX.md)

## Overload 1

### Declaration

```text
SecurityCapabilities:Remove(...: SecurityCapability) -> SecurityCapabilities
```

Returns a new set of capabilities with zero or more deletions.

Returns a new set of capabilities with zero or more deletions.
[SecurityCapability](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SecurityCapability.md) items not present in the original set are
ignored.

### Parameters

**...** — `SecurityCapability` — [SecurityCapability](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SecurityCapability.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Zero or more [SecurityCapability](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SecurityCapability.md) values to remove from the set.

### Returns

**Result 1** — `SecurityCapabilities` — [SecurityCapabilities](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SecurityCapabilities.md)

A new set with the specified capabilities removed.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Overload 2

### Declaration

```text
SecurityCapabilities:Remove(capabilities: SecurityCapabilities) -> SecurityCapabilities
```

Returns a new set of capabilities with the provided set deleted.

Returns a new set of capabilities with the provided set deleted.
[SecurityCapability](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/SecurityCapability.md) items not present in the original set are
ignored.

### Parameters

**capabilities** — `SecurityCapabilities` — [SecurityCapabilities](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SecurityCapabilities.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A `SecurityCapabilities` set whose items are removed from the
original.

### Returns

**Result 1** — `SecurityCapabilities` — [SecurityCapabilities](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SecurityCapabilities.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/SecurityCapabilities.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/SecurityCapabilities#Remove) · [Exact member record](../../../Records/Members/11b1f7160391faeb5c9e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
