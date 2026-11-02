---
title: Secret:AddSuffix — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Secret/methods/Secret:AddSuffix
owner: Secret
namespace: datatypes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Secret.yaml
source_sha256: cdd8be7b81aecfdd90aff24ab5c9b96093815ab020d54505b972ab2dca19d11e
member_sha256: 59928f14bb45d9338cfa46978717da26c9a16f50310398c557f8b6e279eb01e6
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Secret.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Secret:AddSuffix — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Secret.md) · [Owner symbol route](../../../Routes/Datatypes.md#secret) · [Symbol home](../../../INDEX.md)

### Declaration

```text
Secret:AddSuffix(suffix: string) -> Secret
```

Appends a string to the secret content.

Returns a secret formed by concatenating the original secret and the
supplied string parameter. Useful when creating a URL containing a key and
query parameters.

### Parameters

**suffix** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The string to append to the secret content.

### Returns

**Result 1** — `Secret` — [Secret](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Secret.md)

A new Secret with the suffix appended to the original secret value.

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
  "Secret-AddSuffix"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Secret.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Secret#AddSuffix) · [Exact member record](../../../Records/Members/dd0dde3b9ea4e6f2164b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
