---
title: ScriptDocument — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ScriptDocument.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptDocument.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ScriptDocument

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptDocument.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents the ephemeral state of an open document in the Studio Script
Editor, providing APIs for reading and editing code.


A [ScriptDocument](ScriptDocument.md) instance is a proxy of the document of a Studio
Script Editor. It's different from the [LuaSourceContainer](LuaSourceContainer.md) open in the
editor in that it represents the ephemeral state of an open document, and its
representation is in a format that's more suited for reading and editing code
than executing it. In particular, [ScriptDocument](ScriptDocument.md) reflects any changes
that have been made to the open script in Drafts Mode, which the source
property doesn't.

The Script Editor itself exists and changes on a different thread than any
[DataModel](DataModel.md), so the [ScriptDocument](ScriptDocument.md) replicates the open Script
Editor, but it isn't the open editor. Because of the replication, there's
sometimes a slight delay between changing the text in the editor and updating
the [ScriptDocument](ScriptDocument.md). The delay usually occurs because the
[DataModel](DataModel.md) is busy, and it's almost always extremely small, but it
still exists.

The existence of a [ScriptDocument](ScriptDocument.md) indicates that a document is open in
the Script Editor. All [ScriptDocument](ScriptDocument.md) instances have
[ScriptEditorService](ScriptEditorService.md) as its parent. Each instance adheres to the
following encoding conventions:

- All text in [ScriptDocument](ScriptDocument.md) is UTF-8 encoded.
- All line indices are 1-indexed.
- All character indices are 1-indexed and count UTF-8 bytes, not graphemes, so
  the same warning from [TextBox.CursorPosition](TextBox.md) applies: many Unicode
  characters take more than one byte.
- All ranges are inclusive of their start position and exclusive of their end
  position, so start == end implies an empty range.

All APIs for [ScriptDocument](ScriptDocument.md) are at **Plugin** level security.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Methods

### ScriptDocument:CloseAsync

Requests that the editor associated with this document close. Yields the
current thread until the editor responds to the request.


Requests that the editor associated with this document close. Yields the
current thread until the editor responds to the request. If the function
succeeds, it returns (true, nil). If the function fails, it returns
(false, string) as a description of the problem.

This function can't close the command bar.


**Code Samples:** ["ScriptDocument-CloseAsync"]

**Returns**

- result (`Tuple`): A tuple where the first element is `true` if the editor closed
successfully, or `false` followed by a string describing the failure
reason.


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptDocument:EditTextAsync

Replaces the text in the specified range from (`startLine`, `startColumn`)
to (`endLine`, `endColumn`) with newText.


Replaces the text in the specified range from (`startLine`, `startColumn`)
to (`endLine`, `endColumn`) with `newText`. If the range is empty, then
the function inserts the text at (`startLine`, `startColumn`). If the text
cursor is within the specified range, the cursor moves to the end position
of the edit. Otherwise, the text cursor doesn't move. This function yields
the current thread until it receives a reply from the editor about the
edit.

If the function succeeds, it returns (`true`, `nil`).

The function throws an error if:

- The range is invalid.
- The range would slice one Unicode character, for example replace only
  some of the bytes of the unicode character.
- The `newText` itself contains invalid UTF-8.

If the function fails, it returns (false, string). The string is a
description of the problem. The most common failure type is a version
mismatch. This occurs when you try to call `EditTextAsync` during the time
when the [ScriptDocument](ScriptDocument.md) is out of sync with the contents of the
editor. If this happens, you can retry the edit.


**Parameters**

- newText (`string`): The replacement string to insert into the specified range.


- startLine (`int`): The 1-indexed line number where the replacement range begins.


- startCharacter (`int`): The 1-indexed UTF-8 byte offset within `startLine` where the
replacement range begins.


- endLine (`int`): The 1-indexed line number where the replacement range ends
(exclusive).


- endCharacter (`int`): The 1-indexed UTF-8 byte offset within `endLine` where the replacement
range ends (exclusive).


**Returns**

- result (`Tuple`): A tuple where the first element is `true` if the edit was applied
successfully, or `false` followed by a string describing the failure
reason.


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptDocument:ForceSetSelectionAsync

Asks the editor to set its cursor selection to the argument values.


Asks the editor to set its cursor selection to the argument values. Both
anchor arguments must be passed, or neither. If neither is passed, then
they each default to being the same as the corresponding cursor argument.
The editor might decline to update its cursor if the text content of the
document has changed. Unlike
[ScriptDocument:RequestSetSelectionAsync()](ScriptDocument.md), the editor will not
decline to move its cursor if the cursor has moved since the request was
made. Returns (true, nil) if the cursor was updated, and (false, string)
with an explanation string if it was not. Yields the current thread until
the editor replies.


**Code Samples:** ["ScriptDocument-ForceSetSelectionAsync"]

**Parameters**

- cursorLine (`int`): The 1-indexed line number for the cursor position.


- cursorCharacter (`int`): The 1-indexed UTF-8 byte offset within the line for the cursor
position.


- anchorLine (`int?`): The 1-indexed line number for the anchor position. Defaults to
`cursorLine` if not provided.


- anchorCharacter (`int?`): The 1-indexed UTF-8 byte offset within the line for the anchor
position. Defaults to `cursorCharacter` if not provided.


**Returns**

- result (`Tuple`): A tuple where the first element is `true` if the cursor was updated,
or `false` followed by a string explaining why the update was
declined.


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptDocument:GetLine

Returns the text of the specified line. When no argument is provided,
returns the line of the current cursor position.


Returns the text of the specified line. When no argument is provided,
returns the line of the current cursor position.


**Code Samples:** ["ScriptDocument-SelectionChanged-GetLine"]

**Parameters**

- lineIndex (`int?`): The 1-indexed line number to retrieve. Defaults to the current cursor
line if not provided.


**Returns**

- result (`string`): The text content of the specified line as a string.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptDocument:GetLineCount

Returns the number of lines in the document.


Returns the number of lines in the active document.


**Code Samples:** ["ScriptDocument-GetLineCount"]

**Returns**

- result (`int`): The total number of lines in the document.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptDocument:GetScript

Returns the underlying [LuaSourceContainer](LuaSourceContainer.md) instance, if one exists,
otherwise `nil`.


Returns the underlying [LuaSourceContainer](LuaSourceContainer.md) instance, if one exists,
otherwise `nil`.


**Code Samples:** ["ScriptDocument-GetScript"]

**Returns**

- result (`LuaSourceContainer`): The [LuaSourceContainer](LuaSourceContainer.md) that the document is editing, or `nil`
if the document does not represent a script instance in the place
(e.g. the Command Bar is not a real script instance).


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptDocument:GetSelectedText

Gets the text selected in the editor, or an empty string if there is no
selection.


Gets the text selected in the editor, or an empty string if there is no
selection.


**Code Samples:** ["ScriptDocument-HasSelectedText-GetSelectedText"]

**Returns**

- result (`string`): The currently selected text as a string, or an empty string if nothing
is selected.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptDocument:GetSelection

Returns the last known selection of the Script Editor in the format:
`CursorLine, CursorChar, AnchorLine, AnchorChar`. If the Script Editor has
no selection, `CursorLine == AnchorLine` and `CursorChar == AnchorChar`.


Returns the last known selection of the Script Editor in the format:
`CursorLine, CursorChar, AnchorLine, AnchorChar`. If the Script Editor has
no selection, `CursorLine == AnchorLine` and `CursorChar == AnchorChar`.


**Returns**

- result (`Tuple`): CursorLine, CursorChar, AnchorLine, AnchorChar.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptDocument:GetSelectionEnd

Gets the larger of the cursor position and anchor. If the editor has no
selection, they are the same value.


Gets the larger of the cursor position and anchor. If the editor has no
selection, they are the same value.


**Code Samples:** ["ScriptDocument-GetSelectionStart-GetSelectionEnd"]

**Returns**

- result (`Tuple`): A tuple of (line, character) representing the larger of the cursor and
anchor positions, both 1-indexed.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptDocument:GetSelectionStart

Gets the smaller of the cursor position and anchor. If the editor has no
selection, they are the same value.


Gets the smaller of the cursor position and anchor. If the editor has no
selection, they are the same value.


**Code Samples:** ["ScriptDocument-GetSelectionStart-GetSelectionEnd"]

**Returns**

- result (`Tuple`): A tuple of (line, character) representing the smaller of the cursor
and anchor positions, both 1-indexed.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptDocument:GetText

Returns text from the open editor.


Returns text from the open editor. Must be called with 0, 2 or 4
arguments:

- If called with 0 arguments, gets the entire contents of the open editor.
- If called with 2 arguments, gets the text of the document starting at
  (`startLine`, `startColumn`).
- If called with 4 arguments, gets the text of the document starting at
  (`startLine`, `startColumn`) and ending at (`endLine`, `endColumn`).


**Code Samples:** ["ScriptDocument-GetText"]

**Parameters**

- startLine (`int?`): The 1-indexed line number where the text range begins. Optional; omit
all arguments to get the entire document.


- startCharacter (`int?`): The 1-indexed UTF-8 byte offset within `startLine` where the text
range begins.


- endLine (`int?`): The 1-indexed line number where the text range ends (exclusive).
Optional; omit to read from `startLine`/`startCharacter` to the end of
the document.


- endCharacter (`int?`): The 1-indexed UTF-8 byte offset within `endLine` where the text range
ends (exclusive).


**Returns**

- result (`string`): The text content within the specified range as a string.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptDocument:GetViewport

Returns the currently displayed line numbers in the editor change.


Returns the currently displayed line numbers in the editor change. The
editor displays the lines between startLine and endLine, inclusive. The
first and last line might only display partially. For example, only the
topmost pixel of the last line might be on screen. Furthermore, code
folding might hide lines between startLine and endLine.


**Code Samples:** ["ScriptDocument-GetViewport"]

**Returns**

- result (`Tuple`): A tuple of (startLine, endLine) representing the 1-indexed range of
lines currently visible in the editor.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptDocument:HasSelectedText

Returns whether or not the editor has any text selected.


Returns whether or not the editor has any text selected.


**Code Samples:** ["ScriptDocument-HasSelectedText-GetSelectedText"]

**Returns**

- result (`boolean`): `true` if the editor has a non-empty text selection, `false`
otherwise.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptDocument:IsCommandBar

Returns true if the [ScriptDocument](ScriptDocument.md) represents the Command bar.


Returns true if the [ScriptDocument](ScriptDocument.md) represents the Command bar. The
command bar has special rules and limitations in this API:

- Studio creates the Command bar before running plugins, so it doesn't
  always fire the opened event, although it does close and reopen as
  Studio transitions between DataModels.
- You can't edit the Command bar with `EditTextAsync` for security
  reasons.


**Code Samples:** ["ScriptDocument-IsCommandBar"]

**Returns**

- result (`boolean`): `true` if this document represents the Command bar, `false` otherwise.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptDocument:MultiEditTextAsync

Applies a batch of text edits to the document as a single atomic
operation. Yields the current thread until the editor responds.


Applies a batch of text edits to the document as a single atomic
operation, then yields the current thread until it receives a reply from
the editor. Each entry in the `edits` array is a table describing one
replacement, with the same meaning as the arguments to
[ScriptDocument:EditTextAsync()](ScriptDocument.md), and the following fields:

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
problem. As with [ScriptDocument:EditTextAsync()](ScriptDocument.md), the most common
failure is a version mismatch, which occurs when the
[ScriptDocument](ScriptDocument.md) is momentarily out of sync with the contents of the
editor; if this happens, you can retry the edits.


**Parameters**

- edits (`Array`): An array of tables, each describing a text replacement with fields
`NewText`, `StartLine`, `StartCharacter`, `EndLine`, and
`EndCharacter`.


**Returns**

- result (`Tuple`): A tuple where the first element is `true` if all edits were applied
successfully, or `false` followed by a string describing the failure
reason.


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptDocument:RequestSetSelectionAsync

Asks the editor to set its cursor selection to the argument values.


Asks the editor to set its cursor selection to the argument values. Both
anchor arguments must be passed, or neither. If neither is passed, then
they each default to being the same as the corresponding cursor argument.
The editor might decline to update its cursor if the text content of the
document has changed, or the cursor has moved since the request was made.
Returns (true, nil) if the cursor was updated, and (false, string) with an
explanation string if it was not. Yields the current thread until the
editor replies.


**Code Samples:** ["ScriptDocument-RequestSetSelectionAsync"]

**Parameters**

- cursorLine (`int`): The 1-indexed line number for the cursor position.


- cursorCharacter (`int`): The 1-indexed UTF-8 byte offset within the line for the cursor
position.


- anchorLine (`int?`): The 1-indexed line number for the anchor position. Defaults to
`cursorLine` if not provided.


- anchorCharacter (`int?`): The 1-indexed UTF-8 byte offset within the line for the anchor
position. Defaults to `cursorCharacter` if not provided.


**Returns**

- result (`Tuple`): A tuple where the first element is `true` if the cursor was updated,
or `false` followed by a string explaining why the update was
declined.


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

### ScriptDocument:ReviewableTextEditsAsync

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


**Parameters**

- changes (`Array`): An array of tables, each with a `Text` field (the replacement string),
a `StartLine` field (1-indexed line to insert or begin replacing at),
and an optional `EndLine` field (1-indexed last line to replace,
inclusive).


**Returns**

- result (`Tuple`): A tuple where the first element is `true` if the edits were applied
successfully, or `false` followed by a string describing the failure
reason.


**Tags:** ["Yields"]

**Security:** PluginSecurity

**Thread Safety:** Unsafe

## Events

### ScriptDocument.SelectionChanged

Fires when the ScriptDocument changes, including immediately after a text
change.


Fires when the ScriptDocument changes, including immediately after a text
change.


**Code Samples:** ["ScriptDocument-SelectionChanged-GetLine"]

**Parameters**

- positionLine (`int64`): The 1-indexed line number of the cursor position after the change.


- positionCharacter (`int64`): The 1-indexed UTF-8 byte offset of the cursor position after the
change.


- anchorLine (`int64`): The 1-indexed line number of the selection anchor after the change.


- anchorCharacter (`int64`): The 1-indexed UTF-8 byte offset of the selection anchor after the
change.


**Security:** PluginSecurity

### ScriptDocument.ViewportChanged

Fires when the displayed line numbers in the editor change.


Fires when the displayed line numbers in the editor change. See
[ScriptDocument.GetViewport](ScriptDocument.md) for details.


**Code Samples:** ["ScriptDocument-ViewportChanged"]

**Parameters**

- startLine (`int64`): The 1-indexed first line currently visible in the editor viewport.


- endLine (`int64`): The 1-indexed last line currently visible in the editor viewport.


**Security:** PluginSecurity

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#scriptdocument) — 14 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
