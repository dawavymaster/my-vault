---
title: buffer.copy — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/buffer/functions/buffer.copy
owner: buffer
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/buffer.yaml
source_sha256: bb6ec48b6068c30d5876d2efacbe6318ac676521ae186c602f6658045084db8a
member_sha256: a859b00fbc5c221dcaa10570c3def4b338953a939b291eb3a7114f3599a568d2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/buffer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# buffer.copy — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md) · [Owner symbol route](../../../Routes/Libraries.md#buffer) · [Symbol home](../../../INDEX.md)

### Declaration

```text
buffer.copy(target: buffer, targetOffset: number, source: buffer, sourceOffset: number? = 0, count: number?) -> ()
```

Copies bytes between buffers.

Copies `count` bytes from `source` starting at offset `sourceOffset` into
the `target` at `targetOffset`.

It's possible for `source` and `target` to be the same. Copying an
overlapping region inside the same buffer acts as if the source region is
copied into a temporary buffer and then that buffer is copied over to the
target.

### Parameters

**target** — `buffer` — [buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Buffer to copy data into.

**targetOffset** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Offset from the beginning of the buffer memory, starting from `0`.

**source** — `buffer` — [buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Buffer to take the data from.

**sourceOffset** — `number?`

Default field: `0`.

Offset from the beginning of the buffer memory, starting from `0`.

**count** — `number?`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Number of bytes to copy. If omitted, the whole `source` data starting
from `sourceOffset` is taken.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/buffer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/buffer#copy) · [Exact member record](../../../Records/Members/6fe874f034ac7bbc76cf.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
