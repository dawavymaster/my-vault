---
title: vector.sign — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/vector/functions/vector.sign
owner: vector
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/vector.yaml
source_sha256: 283c2df8c017abb82dd77bac84261a9cebef9672f85314f97348c3660e221601
member_sha256: 58132b40c403865857cb98575373a8ad9ba2fdb05903fed30c0c4a56a8e69086
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/vector.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# vector.sign — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/vector.md) · [Owner symbol route](../../../Routes/Libraries.md#vector) · [Symbol home](../../../INDEX.md)

### Declaration

```text
vector.sign(vec: vector) -> vector
```

Applies [math.sign()](../math/sign%20-%20function.md) to every component of the input vector.

Returns a new vector where each component is `1` if the corresponding
input component is positive, `-1` if negative, or `0` if zero. Equivalent
to `vector.create(math.sign(vec.x), math.sign(vec.y), math.sign(vec.z))`.
The behavior for negative zero and `nan` is consistent with `math.sign`.

### Parameters

**vec** — `vector` — [vector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/vector.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The vector whose component signs are extracted.

### Returns

**Result 1** — `vector` — [vector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/vector.md)

A new vector where each component is the sign of the corresponding
input component.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/vector.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/vector#sign) · [Exact member record](../../../Records/Members/332a9512c61bd557fb1c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
