---
title: EncodingService:GetDecompressedBufferSize — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/EncodingService/methods/EncodingService:GetDecompressedBufferSize
owner: EncodingService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/EncodingService.yaml
source_sha256: bbb05059a7a441cdd255b4e3f7cb0f25978c2b5f9297f1208662446110ff5ae3
member_sha256: 415f76d4b6a4ed574b28646bf1f35e1d6e6673e38c80e904191367d438694170
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EncodingService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# EncodingService:GetDecompressedBufferSize — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EncodingService.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#encodingservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
EncodingService:GetDecompressedBufferSize(input: buffer, algorithm: CompressionAlgorithm) -> int?
```

Returns the expected decompressed size of a compressed buffer, or nil if
the size is unknown or invalid.

Reports the size of the decompressed data stored in a compressed
[buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md). If the compressed data doesn't have a size or the size
is corrupted or invalid (larger than 1GB), function returns `nil`. When a
`nil` is returned, attempting to use
[EncodingService.DecompressBuffer](DecompressBuffer%20-%20method.md) on this [buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md) will
throw an error.

### Parameters

**input** — `buffer` — [buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

[buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md) with compressed binary data

**algorithm** — `CompressionAlgorithm` — [CompressionAlgorithm](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CompressionAlgorithm.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

[CompressionAlgorithm](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CompressionAlgorithm.md) used to compress it

### Returns

**Result 1** — `int?`

Integer size of the decompressed data or 'nil'

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Safe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EncodingService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/EncodingService#GetDecompressedBufferSize) · [Exact member record](../../../Records/Members/59136d13c7267f969ecc.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
