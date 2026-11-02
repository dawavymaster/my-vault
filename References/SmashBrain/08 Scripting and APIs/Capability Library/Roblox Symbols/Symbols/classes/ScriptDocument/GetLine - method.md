---
title: ScriptDocument:GetLine — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScriptDocument/methods/ScriptDocument:GetLine
owner: ScriptDocument
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScriptDocument.yaml
source_sha256: e2348a62542209186365286c08383c14d724063432e78f6bd9b78922e2a8940b
member_sha256: 8e5c4eb627708ebbccfe529b7ccc2993eb75962a33c1e0177847caa18cf5142a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptDocument.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScriptDocument:GetLine — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptDocument.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#scriptdocument) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ScriptDocument:GetLine(lineIndex: int? = nil) -> string
```

Returns the text of the specified line. When no argument is provided,
returns the line of the current cursor position.

### Parameters

**lineIndex** — `int?`

Default field: `"nil"`.

The 1-indexed line number to retrieve. Defaults to the current cursor
line if not provided.

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

The text content of the specified line as a string.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "ScriptDocument-SelectionChanged-GetLine"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptDocument.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScriptDocument#GetLine) · [Exact member record](../../../Records/Members/0dead553e6baf7d49ed1.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
