---
title: ScriptDocument:ReviewableTextEditsAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScriptDocument/methods/ScriptDocument:ReviewableTextEditsAsync
owner: ScriptDocument
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScriptDocument.yaml
source_sha256: e2348a62542209186365286c08383c14d724063432e78f6bd9b78922e2a8940b
member_sha256: 0f4c0f8f86855963356d13c065ab1feedafd3a28819140453b5ade7f4c5c9dad
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptDocument.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScriptDocument:ReviewableTextEditsAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptDocument.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#scriptdocument) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ScriptDocument:ReviewableTextEditsAsync(changes: Array) -> Tuple
```

Applies a batch of line-based text edits that appear in the editor as
reviewable inline diffs, allowing users to accept or reject each change.

Applies a batch of line-based text edits to the document that are
presented to the user as reviewable inline diffs in the Script Editor
gutter. Each entry in the `changes` array is a table with the following
fields:

- `Text`: The replacement text to insert. Must be a non-empty string
  unless `EndLine` is provided.
- `StartLine`: The 1-indexed line number where the edit begins. If
  `EndLine` is omitted, the text is inserted before this line. If
  `EndLine` is provided, lines from `StartLine` through `EndLine` are
  replaced.
- `EndLine`: Optional. The 1-indexed last line of the range to replace
  (inclusive). Must be greater than or equal to `StartLine`.

The edits must not overlap or border each other; there must be at least
one unchanged line between any two edits. Edits are applied atomically.
The function throws an error if any entry has invalid fields. If the
function fails due to a version mismatch or other editor-side issue, it
returns (`false`, `string`).

This method cannot be used on the Command bar.

### Parameters

**changes** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An array of tables, each with a `Text` field (the replacement string),
a `StartLine` field (1-indexed line to insert or begin replacing at),
and an optional `EndLine` field (1-indexed last line to replace,
inclusive).

### Returns

**Result 1** — `Tuple`

A tuple where the first element is `true` if the edits were applied
successfully, or `false` followed by a string describing the failure
reason.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptDocument.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScriptDocument#ReviewableTextEditsAsync) · [Exact member record](../../../Records/Members/e694a3a6569ecc846285.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
