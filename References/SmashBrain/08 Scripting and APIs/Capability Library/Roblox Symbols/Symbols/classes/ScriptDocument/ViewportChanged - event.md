---
title: ScriptDocument.ViewportChanged — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScriptDocument/events/ScriptDocument.ViewportChanged
owner: ScriptDocument
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScriptDocument.yaml
source_sha256: e2348a62542209186365286c08383c14d724063432e78f6bd9b78922e2a8940b
member_sha256: c62ebdc3ff47871db0a75f7e11989dc9916b5fe8d8d97f37cdd1f694e327e881
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptDocument.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScriptDocument.ViewportChanged — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptDocument.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#scriptdocument) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ScriptDocument.ViewportChanged(startLine: int64, endLine: int64)
```

Fires when the displayed line numbers in the editor change.

Fires when the displayed line numbers in the editor change. See
[ScriptDocument.GetViewport](GetViewport%20-%20method.md) for details.

### Parameters

**startLine** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The 1-indexed first line currently visible in the editor viewport.

**endLine** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The 1-indexed last line currently visible in the editor viewport.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "capabilities": []
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "ScriptDocument-ViewportChanged"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptDocument.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScriptDocument#ViewportChanged) · [Exact member record](../../../Records/Members/d7c637318a3d432d9afb.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
