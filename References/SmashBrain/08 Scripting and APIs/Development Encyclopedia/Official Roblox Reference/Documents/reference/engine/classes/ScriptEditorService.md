---
title: ScriptEditorService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ScriptEditorService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptEditorService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ScriptEditorService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptEditorService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

This service is used for interacting with [ScriptDocument](ScriptDocument.md) instances.


This service is used for interacting with [ScriptDocument](ScriptDocument.md) instances. It
provides methods to open, find, and list script documents that represent
scripts currently open in the Studio
[Script Editor](../../../studio/script-editor.md). It also enables plugins to
register custom callbacks for autocomplete and script analysis, and fires
events when script documents are opened, closed, or changed.

This service is only available in Studio plugins and the command bar (Plugin
security level).


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Methods

### ScriptEditorService:DeregisterAutocompleteCallback

Removes a previously registered callback with the name `name`.


Removes a previously registered autocomplete callback with the name
`name`. The callback must have been registered with
[ScriptEditorService:RegisterAutocompleteCallback()](ScriptEditorService.md). Throws an
error if no callback with the given name is currently registered.


**Code Samples:** ["ScriptEditorService-DeregisterAutocompleteCallback"]

**Parameters**

- name (`string`): The identifier that was used when registering the callback with
[ScriptEditorService:RegisterAutocompleteCallback()](ScriptEditorService.md).


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptEditorService:DeregisterScriptAnalysisCallback

Removes a previously registered callback with the name `name`.


Removes a previously registered Script Analysis callback with the name
`name`. The callback must have been registered with
[ScriptEditorService:RegisterScriptAnalysisCallback()](ScriptEditorService.md). Throws an
error if no callback with the given name is currently registered.

After the callback is removed, Script Analysis automatically reruns on all
open scripts to update diagnostics.


**Code Samples:** ["ScriptEditorService-DeregisterScriptAnalysisCallback"]

**Parameters**

- name (`string`): The identifier that was used when registering the callback with
[ScriptEditorService:RegisterScriptAnalysisCallback()](ScriptEditorService.md).


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptEditorService:FindScriptDocument

Returns the open [ScriptDocument](ScriptDocument.md) corresponding to the given
[LuaSourceContainer](LuaSourceContainer.md), or `nil` if the given script is not open.


Returns the open [ScriptDocument](ScriptDocument.md) corresponding to the given
[LuaSourceContainer](LuaSourceContainer.md), or `nil` if the given script is not open.

A [ScriptDocument](ScriptDocument.md) only exists while the script has an open tab in
the Script Editor. If the script's editor tab is closed, this method
returns `nil` even if the script instance still exists in the DataModel.


**Code Samples:** ["ScriptDocument-CloseAsync", "ScriptDocument-ViewportChanged"]

**Parameters**

- script (`LuaSourceContainer`): The [LuaSourceContainer](LuaSourceContainer.md) (such as a [Script](Script.md),
[LocalScript](LocalScript.md), or [ModuleScript](https://create.roblox.com/docs/reference/engine/classes/ModuleScript.md%29) to find the open
document for.


**Returns**

- result (`ScriptDocument`): The open [ScriptDocument](ScriptDocument.md) corresponding to the given script, or
nil if the script is not currently open in the Script Editor.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptEditorService:GetEditorSource

Returns the edit-time source for the given script.


Returns the edit-time source for the given script.

If the script is open in the
[Script Editor](../../../studio/script-editor.md), this method returns the
text currently being displayed in the editor. If the script is not open in
the editor, the method returns the text that the editor would display if
it's opened. The edit-time source is not always be consistent with the
[Script.Source](Script.md) property.


**Parameters**

- script (`LuaSourceContainer`): The [LuaSourceContainer](LuaSourceContainer.md) to retrieve the edit-time source text
for.


**Returns**

- result (`string`): The edit-time source text of the script as a string.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptEditorService:GetScriptDocuments

Returns an array of the currently open script documents, including the
command bar.


Returns an array of the currently open script documents, including the
command bar. Each entry is a [ScriptDocument](ScriptDocument.md) representing one open
editor tab. The command bar's document can be identified with
[ScriptDocument:IsCommandBar()](ScriptDocument.md) if you need to exclude it.


**Code Samples:** ["ScriptEditorService-GetScriptDocuments"]

**Returns**

- result (`List<ScriptDocument>`): An array of [ScriptDocument](ScriptDocument.md) objects representing all currently
open editor tabs, including the command bar.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptEditorService:OpenScriptDocumentAsync

Requests that a Script Editor open the specified script. Returns (true,
nil) if the request succeeds. Returns (false, string) if the request
fails, with a string that describes the problem.


Requests that a Script Editor open the specified script. Returns (true,
nil) if the request succeeds. Returns (false, string) if the request
fails, with a string that describes the problem.

If the script is already open, this function succeeds and switches tabs to
the associated editor.


**Code Samples:** ["ScriptEditorService-OpenScriptDocumentAsync", "ScriptEditorService-OpenScriptDocumentAsync-InitialReadOnlyReasons"]

**Parameters**

- script (`LuaSourceContainer`): The [LuaSourceContainer](LuaSourceContainer.md) to open in the Script Editor.


- options (`Dictionary`): A dictionary that supports the following options:

- `Temporary` &mdash; Boolean. Whether to open the script in a preview
  tab. Default is false.
- `HighlightRange` &mdash; A nested dictionary containing a line and
  character range to highlight in the editor. Example:
  `HighlightRange = { Start = { Line = 10, Character = 1 }, End = { Line = 15, Character = 20 }}`.
- `InitialReadOnlyReasons` &mdash; An array of strings. Reasons to add
  with [ScriptDocument:AddReadOnlyReasonsAsync()](ScriptDocument.md) once the
  editor opens, so the script is read-only as soon as the call
  returns. Example:
  `InitialReadOnlyReasons = { "MyPluginTemplateScript" }`.


**Returns**

- result (`Tuple`): A tuple where the first value is a boolean indicating success and the
second is nil on success or a string describing the problem on
failure.


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptEditorService:RegisterAutocompleteCallback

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
- `textDocument.document` is the open [ScriptDocument](ScriptDocument.md) you are
  completing in, if it exists.
- `textDocument.script` is the [LuaSourceContainer](LuaSourceContainer.md) you are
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
  completion item. See the [CompletionItemTag](../enums/CompletionItemTag.md) for details on their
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


**Code Samples:** ["ScriptEditorService-RegisterAutocompleteCallback"]

**Parameters**

- name (`string`): A unique identifier for this callback, used to deregister it later
with [ScriptEditorService:DeregisterAutocompleteCallback()](ScriptEditorService.md).


- priority (`int`): The invocation order among registered callbacks; lower values run
first.


- callbackFunction (`Function`): The function invoked during autocomplete with the signature
`(Request: table, Response: table) -> table`.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptEditorService:RegisterScriptAnalysisCallback

Registers a Script Analysis callback `callbackFunction` named `name` with
`priority`.


Registers a Script Analysis callback `callbackFunction` named `name` with
`priority`. When Script Analysis in Studio runs, all registered callbacks
call in order of ascending priority. Each callback is intended to return a
response table matching the format specified below. Callbacks should not
yield.

The request table has the following format, where `script` is the
`LuaSourceContainer` that is going to be analyzed.

```
type Request = {
  script: LuaSourceContainer?
}
```

The response table has the following format, where `diagnostics` is an
array of diagnostic tables. Each diagnostic table has the entries listed
below.

```
type Response = {
  diagnostics: {
    {
      range: {
        start: {
          line: number,
          character: number,
        },
        ["end"]: {
          line: number,
          character: number,
        }
      },
      code: string?,
      message: string,
      severity: Enum.Severity?,
      codeDescription: { href: string }?
    }
  }
}
```

- `range` represents a text range that should be highlighted by the
  linter, providing what line/character to start highlighting and what
  line/character to stop highlighting.
- `code` is a label for the message.
- `message` is a warning message to be displayed for the line. This will
  also appear on a tooltip when the user hovers their cursor over the line
  in the Script Editor.
- `severity` is a [Severity](../enums/Severity.md) value for the diagnostics. This
  determines how the diagnostic is categorized in the Script Analysis tool
  in Studio, as well as how text is highlighted in the Script Editor.
- `codeDescription` links to a relevant page on the creator docs. This URL
  must be an `https` request to `create.roblox.com`; no other URLs display
  in the editor.


**Code Samples:** ["ScriptEditorService-RegisterScriptAnalysisCallback"]

**Parameters**

- name (`string`): A unique identifier for this callback, used to deregister it later
with [ScriptEditorService:DeregisterScriptAnalysisCallback()](ScriptEditorService.md).


- priority (`int`): The invocation order among registered callbacks; lower values run
first.


- callbackFunction (`Function`): The function invoked during Script Analysis with the signature
`(Request: table) -> table`, returning a response containing
diagnostics.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptEditorService:UpdateSourceAsync

Generates new content from the old script and updates the script editor if
it's open, or the [Script](Script.md) instance if the script editor is closed.


Returns the edit-time [Script.Source](Script.md) for the given script.

This function calls the passed callback using the old contents of the
script to calculate the new contents of the script.

If the script is open in the
[Script Editor](../../../studio/script-editor.md), then it issues a
request to the editor to update its source. The editor may reject this
update if the [Script.Source](Script.md) property was out of date with the
user's version of the script when this function was called, in which case
the callback will be re-invoked and the attempt will be repeated.

The callback may not yield. If the callback returns `nil`, the operation
is cancelled. This function yields until the operation is cancelled or
succeeds.

If the script is not open in the editor, the new content updates to the
script source, which is the text the editor would display if it is opened.


**Code Samples:** ["ScriptEditorService-UpdateSourceAsync"]

**Parameters**

- script (`LuaSourceContainer`): Script instance to be updated.


- callback (`Function`): The function to return new script content.


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

## Events

### ScriptEditorService.TextDocumentDidChange

Fires just after a [ScriptDocument](ScriptDocument.md) changes.


Fires just after a [ScriptDocument](ScriptDocument.md) changes. The `textChanged` is an
array of change structures of the format:

`{ range : { start : { line : number, character : number }, end : { line : number, character : number } }, text: string }`


**Code Samples:** ["ScriptEditorService-TextDocumentDidChange"]

**Parameters**

- document (`ScriptDocument`): The [ScriptDocument](ScriptDocument.md) that changed.


- changesArray (`Variant`): An array of change structures, each describing a range that was
replaced and the new text.


**Security:** PluginSecurity

### ScriptEditorService.TextDocumentDidClose

Fires just before a [ScriptDocument](ScriptDocument.md) object is destroyed, which
happens right after the script editor closes.


Fires just before a [ScriptDocument](ScriptDocument.md) object is destroyed, which
happens right after the script editor closes. After this event fires, the
[ScriptDocument](ScriptDocument.md) enters a "Closed" state, and trying to call its
methods throws an error. [ScriptDocument](ScriptDocument.md) objects aren't reusable,
even if the script editor reopens the same script.


**Code Samples:** ["ScriptEditorService-TextDocumentDidClose"]

**Parameters**

- oldDocument (`ScriptDocument`): The [ScriptDocument](ScriptDocument.md) that is about to be destroyed.


**Security:** PluginSecurity

### ScriptEditorService.TextDocumentDidOpen

Fires just after a [ScriptDocument](ScriptDocument.md) object is created and parented
to the service, which happens right after the script editor opens.


Fires just after a [ScriptDocument](ScriptDocument.md) object is created and parented
to the service, which happens right after the script editor opens. The
[ScriptDocument](ScriptDocument.md) passed to the handler is fully initialized and
ready to read or modify. This event also fires for the command bar
document.


**Code Samples:** ["ScriptEditorService-TextDocumentDidOpen"]

**Parameters**

- newDocument (`ScriptDocument`): The newly created [ScriptDocument](ScriptDocument.md) representing the opened
editor tab.


**Security:** PluginSecurity

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#scripteditorservice) — 12 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
