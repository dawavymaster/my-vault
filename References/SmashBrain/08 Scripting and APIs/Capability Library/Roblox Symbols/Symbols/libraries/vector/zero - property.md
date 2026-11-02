---
title: vector.zero — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/vector/properties/vector.zero
owner: vector
namespace: libraries
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/vector.yaml
source_sha256: 283c2df8c017abb82dd77bac84261a9cebef9672f85314f97348c3660e221601
member_sha256: ed07dafa6f353057b4973b59bcb37729e1427bc3ee5b32b74f0279b5fd6e7fc2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/vector.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# vector.zero — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/vector.md) · [Owner symbol route](../../../Routes/Libraries.md#vector) · [Symbol home](../../../INDEX.md)

### Declaration

```text
vector.zero: vector
```

Constant vector with all components set to `0`.

A pre-allocated constant equivalent to `vector.create(0, 0, 0)`. Useful as
a default value or additive identity in vector arithmetic without
allocating a new vector each time.

**Type:** `vector` — [vector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/vector.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/vector.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/vector#zero) · [Exact member record](../../../Records/Members/50b7db8e461778241db6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
