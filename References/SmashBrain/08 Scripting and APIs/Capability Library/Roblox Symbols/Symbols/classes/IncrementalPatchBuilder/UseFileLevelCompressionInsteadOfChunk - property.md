---
title: IncrementalPatchBuilder.UseFileLevelCompressionInsteadOfChunk — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/IncrementalPatchBuilder/properties/IncrementalPatchBuilder.UseFileLevelCompressionInsteadOfChunk
owner: IncrementalPatchBuilder
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/IncrementalPatchBuilder.yaml
source_sha256: b5573984605d252957daef9b78dff456cb126c3a020701a19fefa55f73c67fdd
member_sha256: 262ca7ab07d16923dad7809862b1c488d38d04f34152b4ee54e6bcae436dc945
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IncrementalPatchBuilder.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# IncrementalPatchBuilder.UseFileLevelCompressionInsteadOfChunk — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IncrementalPatchBuilder.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#incrementalpatchbuilder) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
IncrementalPatchBuilder.UseFileLevelCompressionInsteadOfChunk: boolean
```

Whether per-chunk compression is skipped so that the patch is compressed
at the file level instead.

Defaults to `false`. When `true`, the builder disables the serializer's
per-chunk compression, storing the patch's chunks uncompressed so that
compression can be applied at the file level instead. This property takes
precedence over
[ZstdCompression](ZstdCompression%20-%20property.md): when it
is `true`, the Zstandard setting has no effect.

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IncrementalPatchBuilder.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/IncrementalPatchBuilder#UseFileLevelCompressionInsteadOfChunk) · [Exact member record](../../../Records/Members/74fc8f7563b7c125cc17.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
