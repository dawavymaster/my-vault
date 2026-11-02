---
title: buffer.fromstring — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/buffer/functions/buffer.fromstring
owner: buffer
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/buffer.yaml
source_sha256: bb6ec48b6068c30d5876d2efacbe6318ac676521ae186c602f6658045084db8a
member_sha256: 92b6e3f731687d6e780d4200aac6df34b7723792a39161d11cbdca8c8a4d7deb
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/buffer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# buffer.fromstring — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md) · [Owner symbol route](../../../Routes/Libraries.md#buffer) · [Symbol home](../../../INDEX.md)

### Declaration

```text
buffer.fromstring(str: string) -> buffer
```

Creates a buffer from a string.

Creates a buffer initialized to the contents of the string. The size of
the buffer equals the length of the string.

### Parameters

**str** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The string whose bytes initialize the new buffer.

### Returns

**Result 1** — `buffer` — [buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/buffer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/buffer#fromstring) · [Exact member record](../../../Records/Members/f50915c956dd6546db58.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
