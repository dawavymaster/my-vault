---
title: buffer.readu8 — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/buffer/functions/buffer.readu8
owner: buffer
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/buffer.yaml
source_sha256: bb6ec48b6068c30d5876d2efacbe6318ac676521ae186c602f6658045084db8a
member_sha256: 955ad3ecb2b6016da68ddfe35ca2ebb2e7df476a40b64bf37b9ccb4380d9c5a5
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/buffer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# buffer.readu8 — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md) · [Owner symbol route](../../../Routes/Libraries.md#buffer) · [Symbol home](../../../INDEX.md)

### Declaration

```text
buffer.readu8(b: buffer, offset: number) -> number
```

Reads an 8-bit unsigned integer from the buffer.

Reads the data from the buffer by reinterpreting bytes at the offset as an
8-bit unsigned integer and converting it into a number.

### Parameters

**b** — `buffer` — [buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The buffer to read from.

**offset** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Offset from the beginning of the buffer memory, starting from `0`.

### Returns

**Result 1** — `number`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/buffer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/buffer#readu8) · [Exact member record](../../../Records/Members/dd21bc30aa9253c1b3d9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
