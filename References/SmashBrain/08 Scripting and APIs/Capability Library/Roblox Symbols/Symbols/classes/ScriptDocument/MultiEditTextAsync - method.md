---
title: ScriptDocument:MultiEditTextAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScriptDocument/methods/ScriptDocument:MultiEditTextAsync
owner: ScriptDocument
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScriptDocument.yaml
source_sha256: e2348a62542209186365286c08383c14d724063432e78f6bd9b78922e2a8940b
member_sha256: 80d9ebf8eb7dedede4da85b81ec1840414185d791e0955c8ae75ee735b217909
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptDocument.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScriptDocument:MultiEditTextAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptDocument.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#scriptdocument) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ScriptDocument:MultiEditTextAsync(edits: Array) -> Tuple
```

Applies a batch of text edits to the document as a single atomic
operation. Yields the current thread until the editor responds.

Applies a batch of text edits to the document as a single atomic
operation, then yields the current thread until it receives a reply from
the editor. Each entry in the `edits` array is a table describing one
replacement, with the same meaning as the arguments to
[ScriptDocument:EditTextAsync()](EditTextAsync%20-%20method.md), and the following fields:

- `NewText`: The replacement text.
- `StartLine`: The line of the start of the range to replace.
- `StartCharacter`: The character of the start of the range to replace.
- `EndLine`: The line of the end of the range to replace.
- `EndCharacter`: The character of the end of the range to replace.

The edits are applied together, so either all of them succeed or none of
them are applied. Before applying any edit, the function validates every
edit and throws an error if:

- Any range is invalid.
- Any range would slice one Unicode character, for example replace only
  some of the bytes of the unicode character.
- Any `NewText` itself contains invalid UTF-8.
- The ranges of two edits overlap.

If the function succeeds, it returns (`true`, `nil`). If the function
fails, it returns (`false`, `string`), where the string describes the
problem. As with [ScriptDocument:EditTextAsync()](EditTextAsync%20-%20method.md), the most common
failure is a version mismatch, which occurs when the
[ScriptDocument](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptDocument.md) is momentarily out of sync with the contents of the
editor; if this happens, you can retry the edits.

### Parameters

**edits** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An array of tables, each describing a text replacement with fields
`NewText`, `StartLine`, `StartCharacter`, `EndLine`, and
`EndCharacter`.

### Returns

**Result 1** — `Tuple`

A tuple where the first element is `true` if all edits were applied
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptDocument.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScriptDocument#MultiEditTextAsync) · [Exact member record](../../../Records/Members/2ef394af9202ff9fc2d5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
