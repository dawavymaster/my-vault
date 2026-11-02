---
title: ScriptEditorService:RegisterAutocompleteCallback — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScriptEditorService/methods/ScriptEditorService:RegisterAutocompleteCallback
owner: ScriptEditorService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScriptEditorService.yaml
source_sha256: 4e75d7381c94ecd73d41a2ae65055f13daaecf982b30b0c926b193248363f55e
member_sha256: dee570a059c954a7bd12d08d79acc3dd80e6504ad4b87fb35a9b81876460d9ba
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptEditorService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScriptEditorService:RegisterAutocompleteCallback — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptEditorService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#scripteditorservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ScriptEditorService:RegisterAutocompleteCallback(name: string, priority: int, callbackFunction: Function) -> ()
```

Registers an autocomplete callback `callbackFunction` named `name` with
priority `priority`.

Registers an autocomplete callback `callbackFunction` named `name` with
priority `priority`.

When the Script Editor invokes autocomplete, all registered autocomplete
callbacks call in order of ascending priority with the autocomplete
request and response. Multiple callbacks may share a priority, but then
their calling order is unpredictable. Each callback is intended to return
a response table with the same format as the response input table.
Callbacks shouldn't yield. The first callback invoked receives the
internal autocomplete's response as its response table, and subsequent
callbacks receive the previous callback's output as their response table.
Callbacks may either modify the passed table or return a new table of the
same format.

The `callbackFunction` must have the following type:
`(Request: table, Response: table) -> table`

The Request table has the following format:

```lua
type Request = {
  position: {
    line: number,
    character: number
  },
  textDocument: {
    document: ScriptDocument?,
    script: LuaSourceContainer?
  }
}
```

- `position` is the one-indexed cursor position where you are
  autocompleting.
- `textDocument.document` is the open [ScriptDocument](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptDocument.md) you are
  completing in, if it exists.
- `textDocument.script` is the [LuaSourceContainer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LuaSourceContainer.md) you are
  completing in, if it exists.

If both `textDocument.document` and `textDocument.script` are present,
then they correspond to each other:
`req.textDocument.document:GetScript() == req.textDocument.script`

The Response table has the following format:

```
type Response = {
  items: {
    {
      label: string, -- The label
      kind: Enum.CompletionItemKind?,
      tags: {Enum.CompletionItemTag}?,
      detail: string?,
      documentation: {
        value: string,
      }?,
      overloads: number?,
      learnMoreLink: string?,
      codeSample: string?,
      preselect: boolean?,
      textEdit: {
        newText: string,
        insert: { start: { line: number, character: number }, ["end"]: { line: number, character: number } },
        replace: { start: { line: number, character: number }, ["end"]: { line: number, character: number } },
      }?
    }
  }
}
```

- `Response.items` is an array of the completion items. The order of this
  array is insignificant, and it resorts in the editor as the user types.
- `Response.items[n].label` is the label of the item which display in the
  autocomplete menu.
- `Response.items[n].kind` specifies what type of autocomplete item this
  is. Primarily this controls the icon given to the item in the editor.
  Not all kinds have a unique icon. If not specified, the editor uses the
  "Text" icon. Unsupported kinds default to displaying the "Property"
  icon.
- `Response.items[n].tags` specifies an array of tags describing this
  completion item. See the [CompletionItemTag](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CompletionItemTag.md) for details on their
  function.
- `Response.items[n].details` specifies a string describing details about
  the completion item. For default items, this is a string representation
  of their type. Note that, in order for the documentation widget to
  display, `documentation` must be present, but `documentation.value` may
  be empty.
- `Response.items[n].documentation` specifies the main body of the
  documentation in its `value` field. `documentation` is present, even if
  value is empty, so the documentation window displays if either details
  or overloads are specified.
- `Response.items[n].overloads` specifies the number of overloads of a
  function autocompletion.
- `Response.items[n].learnMoreLink` links to a relevant page on the
  creator docs. This URL must be a `https` request to create.roblox.com;
  no other URLs display in the editor.
- `Response.items[n].codeSample` specifies a sample use of the completion
  item. `documentation` must be non-empty to display this field.
- `Response.items[n].preselect` If true, the editor sorts this completion
  item ahead of all others and selects it for the user by default. No
  effect if false or missing.
- `Response.items[n].textEdit` If present, accepting the completion
  applies this text edit - inserting or replacing the span between the
  positions start and end with newText.

If a callback returns a malformed result or encounters an error, the
editor discards the modified Response table and uses the built-in
autocomplete result list.

### Parameters

**name** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A unique identifier for this callback, used to deregister it later
with [ScriptEditorService:DeregisterAutocompleteCallback()](DeregisterAutocompleteCallback%20-%20method.md).

**priority** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The invocation order among registered callbacks; lower values run
first.

**callbackFunction** — `Function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The function invoked during autocomplete with the signature
`(Request: table, Response: table) -> table`.

### Returns

**Result 1** — `()`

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
  "ScriptEditorService-RegisterAutocompleteCallback"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptEditorService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScriptEditorService#RegisterAutocompleteCallback) · [Exact member record](../../../Records/Members/07e7a86b3878ff2391b2.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
