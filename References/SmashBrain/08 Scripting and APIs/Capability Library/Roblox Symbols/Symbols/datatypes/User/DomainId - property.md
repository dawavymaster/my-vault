---
title: User.DomainId — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/User/properties/User.DomainId
owner: User
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/User.yaml
source_sha256: edd03d4c188641c83ed05430694e65de01de4b32abf1a98d8c7d7fce7969d128
member_sha256: e2b11ae58e065356b782540237ced763c4a070f35d67ee18f40d821e9d3571b8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/User.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# User.DomainId — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md) · [Owner symbol route](../../../Routes/Datatypes.md#user) · [Symbol home](../../../INDEX.md)

### Declaration

```text
User.DomainId: int64
```

The identifier of the specific domain instance.

The identifier of the specific domain instance that this user ID is scoped
to. For [DomainType.EXPERIENCE](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DomainType.md), this is the universe ID. For
[DomainType.OAUTH](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DomainType.md), this is the application ID.

**Type:** `int64`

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/User.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/User#DomainId) · [Exact member record](../../../Records/Members/8eb4c533508f2ba38f94.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
