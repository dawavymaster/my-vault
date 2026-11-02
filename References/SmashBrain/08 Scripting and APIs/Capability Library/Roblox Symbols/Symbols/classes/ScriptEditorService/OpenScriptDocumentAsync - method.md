---
title: ScriptEditorService:OpenScriptDocumentAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScriptEditorService/methods/ScriptEditorService:OpenScriptDocumentAsync
owner: ScriptEditorService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScriptEditorService.yaml
source_sha256: 4e75d7381c94ecd73d41a2ae65055f13daaecf982b30b0c926b193248363f55e
member_sha256: ccc51d7f0db9532b92341242839d2ec394df5022cd56150fe54e83ce66b513eb
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptEditorService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScriptEditorService:OpenScriptDocumentAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptEditorService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#scripteditorservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ScriptEditorService:OpenScriptDocumentAsync(script: LuaSourceContainer, options: Dictionary = nil) -> Tuple
```

Requests that a Script Editor open the specified script. Returns (true,
nil) if the request succeeds. Returns (false, string) if the request
fails, with a string that describes the problem.

Requests that a Script Editor open the specified script. Returns (true,
nil) if the request succeeds. Returns (false, string) if the request
fails, with a string that describes the problem.

If the script is already open, this function succeeds and switches tabs to
the associated editor.

### Parameters

**script** — `LuaSourceContainer` — [LuaSourceContainer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LuaSourceContainer.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [LuaSourceContainer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LuaSourceContainer.md) to open in the Script Editor.

**options** — `Dictionary`

Default field: `"nil"`.

A dictionary that supports the following options:

- `Temporary` &mdash; Boolean. Whether to open the script in a preview
  tab. Default is false.
- `HighlightRange` &mdash; A nested dictionary containing a line and
  character range to highlight in the editor. Example:
  `HighlightRange = { Start = { Line = 10, Character = 1 }, End = { Line = 15, Character = 20 }}`.
- `InitialReadOnlyReasons` &mdash; An array of strings. Reasons to add
  with [ScriptDocument:AddReadOnlyReasonsAsync()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptDocument.md) once the
  editor opens, so the script is read-only as soon as the call
  returns. Example:
  `InitialReadOnlyReasons = { "MyPluginTemplateScript" }`.

### Returns

**Result 1** — `Tuple`

A tuple where the first value is a boolean indicating success and the
second is nil on success or a string describing the problem on
failure.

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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "ScriptEditorService-OpenScriptDocumentAsync",
  "ScriptEditorService-OpenScriptDocumentAsync-InitialReadOnlyReasons"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptEditorService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScriptEditorService#OpenScriptDocumentAsync) · [Exact member record](../../../Records/Members/50348ee047898e31ceda.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
