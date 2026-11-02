---
title: ScriptEditorService.TextDocumentDidClose — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScriptEditorService/events/ScriptEditorService.TextDocumentDidClose
owner: ScriptEditorService
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScriptEditorService.yaml
source_sha256: 4e75d7381c94ecd73d41a2ae65055f13daaecf982b30b0c926b193248363f55e
member_sha256: 35b08efb11dc6af9dc00695fb41e3ad3f0f813ed7f32ee9f4cff150ab885df7a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptEditorService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScriptEditorService.TextDocumentDidClose — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptEditorService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#scripteditorservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ScriptEditorService.TextDocumentDidClose(oldDocument: ScriptDocument)
```

Fires just before a [ScriptDocument](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptDocument.md) object is destroyed, which
happens right after the script editor closes.

Fires just before a [ScriptDocument](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptDocument.md) object is destroyed, which
happens right after the script editor closes. After this event fires, the
[ScriptDocument](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptDocument.md) enters a "Closed" state, and trying to call its
methods throws an error. [ScriptDocument](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptDocument.md) objects aren't reusable,
even if the script editor reopens the same script.

### Parameters

**oldDocument** — `ScriptDocument` — [ScriptDocument](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptDocument.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [ScriptDocument](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptDocument.md) that is about to be destroyed.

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
  "ScriptEditorService-TextDocumentDidClose"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptEditorService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScriptEditorService#TextDocumentDidClose) · [Exact member record](../../../Records/Members/d58522166d49a2e2d872.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
