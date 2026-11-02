---
title: EncodingService:Base64Encode — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/EncodingService/methods/EncodingService:Base64Encode
owner: EncodingService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/EncodingService.yaml
source_sha256: bbb05059a7a441cdd255b4e3f7cb0f25978c2b5f9297f1208662446110ff5ae3
member_sha256: 858d4257c91d3566a3ec704fb85a0a52c70386889b00b8bb34fd70c83b9b31df
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EncodingService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# EncodingService:Base64Encode — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EncodingService.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#encodingservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
EncodingService:Base64Encode(input: buffer) -> buffer
```

Encodes binary data from a buffer into Base64 format, returning the result
as a new buffer.

Method takes a [buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md) with binary data and encodes it using
Base64.

Encoded result is returned as a new [buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md).

### Parameters

**input** — `buffer` — [buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

[buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md) containing binary data to encode

### Returns

**Result 1** — `buffer` — [buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md)

[buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md) with the encoded result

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EncodingService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/EncodingService#Base64Encode) · [Exact member record](../../../Records/Members/d2f4a402b62100558066.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
