---
title: EncodingService:CompressBuffer — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/EncodingService/methods/EncodingService:CompressBuffer
owner: EncodingService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/EncodingService.yaml
source_sha256: bbb05059a7a441cdd255b4e3f7cb0f25978c2b5f9297f1208662446110ff5ae3
member_sha256: e53fb9bfa2c0ec6be6aae0c0ebf09c09ca8cf0dbfd90207ef30b89f48e640e0c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EncodingService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# EncodingService:CompressBuffer — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EncodingService.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#encodingservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
EncodingService:CompressBuffer(input: buffer, algorithm: CompressionAlgorithm, compressionLevel: int = 1) -> buffer
```

Compresses binary buffer data using the specified algorithm and
compression level.

Compresses the binary data stored in a [buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md) using the
specified compression algorithm and compression level. The higher the
compression level, the longer it takes to compress, but the resulting
compression ratio might increase.

For [CompressionAlgorithm.Zstd](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CompressionAlgorithm.md), the allowed compression values are
from -7 to 22 inclusive.

### Parameters

**input** — `buffer` — [buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

[buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md) with binary data to compress

**algorithm** — `CompressionAlgorithm` — [CompressionAlgorithm](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CompressionAlgorithm.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

[CompressionAlgorithm](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CompressionAlgorithm.md) to use for compression

**compressionLevel** — `int`

Default field: `1`.

optional integer compression level to use

### Returns

**Result 1** — `buffer` — [buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md)

[buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md) with compressed binary data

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EncodingService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/EncodingService#CompressBuffer) · [Exact member record](../../../Records/Members/3b3570b6fc8a7473a84c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
