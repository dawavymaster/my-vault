---
title: vector.max — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/vector/functions/vector.max
owner: vector
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/vector.yaml
source_sha256: 283c2df8c017abb82dd77bac84261a9cebef9672f85314f97348c3660e221601
member_sha256: 780f9cb5bb110dd8669438bc6f2fc0814170504d7b3c93c14978f9b120e185ed
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/vector.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# vector.max — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/vector.md) · [Owner symbol route](../../../Routes/Libraries.md#vector) · [Symbol home](../../../INDEX.md)

### Declaration

```text
vector.max(...: vector) -> vector
```

Applies [math.max()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/math.md) to the corresponding components of the input
vectors.

Returns a new vector where each component is the maximum of the
corresponding components across all input vectors. Accepts a variadic
number of vectors (at least one). When a component is `nan` in one vector
but a valid number in another, the valid number is used.

### Parameters

**...** — `vector` — [vector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/vector.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

One or more vectors to compare component-wise.

### Returns

**Result 1** — `vector` — [vector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/vector.md)

A new vector where each component is the maximum of the corresponding
components across all inputs.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/vector.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/vector#max) · [Exact member record](../../../Records/Members/a5a9b4c49e94e209831d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
