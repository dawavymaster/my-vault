---
title: IncrementalPatchBuilder.ZstdCompression — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/IncrementalPatchBuilder/properties/IncrementalPatchBuilder.ZstdCompression
owner: IncrementalPatchBuilder
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/IncrementalPatchBuilder.yaml
source_sha256: b5573984605d252957daef9b78dff456cb126c3a020701a19fefa55f73c67fdd
member_sha256: 6e8b08b816d871367b70c06e00c84df1396c67fbf032c462dc39dbfd00d36184
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IncrementalPatchBuilder.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# IncrementalPatchBuilder.ZstdCompression — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IncrementalPatchBuilder.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#incrementalpatchbuilder) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
IncrementalPatchBuilder.ZstdCompression: boolean
```

Whether per-chunk compression of the patch uses the Zstandard algorithm.

Defaults to `false`. When `true`, the builder compresses the patch's
chunks with the Zstandard algorithm. This applies only while
[UseFileLevelCompressionInsteadOfChunk](UseFileLevelCompressionInsteadOfChunk%20-%20property.md)
is at its default of `false`, because that property takes precedence and
disables per-chunk compression entirely.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IncrementalPatchBuilder.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/IncrementalPatchBuilder#ZstdCompression) · [Exact member record](../../../Records/Members/c4b812942a07a96c3cbc.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
