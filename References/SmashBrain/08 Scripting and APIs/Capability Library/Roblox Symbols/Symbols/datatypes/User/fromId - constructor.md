---
title: User.fromId — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/User/constructors/User.fromId
owner: User
namespace: datatypes
kind: constructors
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/User.yaml
source_sha256: edd03d4c188641c83ed05430694e65de01de4b32abf1a98d8c7d7fce7969d128
member_sha256: f407c69e7491cef6b97082ccabd7a049c1fa4255355edd1747aba7a72f708435
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/User.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# User.fromId — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md) · [Owner symbol route](../../../Routes/Datatypes.md#user) · [Symbol home](../../../INDEX.md)

### Declaration

```text
User.fromId(domainUserId: int64)
```

Creates a [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md) from a domain user ID within the current
experience.

Creates a new [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md) from the given domain user ID, using the
current experience as the domain. The ID must be a valid domain user ID
(above the global user ID range).

### Parameters

**domainUserId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The domain-scoped user ID to construct the User from. Must be above
the global user ID range.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "User-fromId"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/User.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/User#fromId) · [Exact member record](../../../Records/Members/ef4be8e4a844b1dae48d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
