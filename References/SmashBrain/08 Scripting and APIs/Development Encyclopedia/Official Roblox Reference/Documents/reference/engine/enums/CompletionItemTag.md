---
title: CompletionItemTag — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CompletionItemTag.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CompletionItemTag.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CompletionItemTag

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CompletionItemTag.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines the tags for completion items in
[ScriptEditorService:RegisterAutocompleteCallback()](../classes/ScriptEditorService.md).


Determines the tags for completion items in
[ScriptEditorService:RegisterAutocompleteCallback()](../classes/ScriptEditorService.md).


## Items

### Deprecated

Indicates that the completion is deprecated, applying a penalty towards
its score and crossing it out in the completion list.


**Value:** 1

### IncorrectIndexType

Indicates that the completion is a member and being accessed with the
wrong index type (e.g. using `:` to access a property), hiding it from the
completion list.


**Value:** 2

### PluginPermissions

Indicates that the completion requires Plugin security level to access,
hiding it if the client lacks this level.


**Value:** 3

### CommandLinePermissions

Indicates that the completion requires Command line security level to
access, hiding it if the client lacks this level.


**Value:** 4

### RobloxPermissions

Indicates that the completion requires core script security level to
access, hiding it if the client lacks this level.


**Value:** 5

### AddParens

Instructs the editor to add parentheses before the cursor after inserting
the given completion, if accepted.


**Value:** 6

### PutCursorInParens

Instructs the editor to add parentheses before the cursor and move the
cursor into the parentheses after inserting the given completion, if
accepted.


**Value:** 7

### TypeCorrect

Indicates that the completion is type correct in the current context,
granting a bonus to its score.


**Value:** 8

### ClientServerBoundaryViolation

Indicates that the completion is being accessed from the wrong side of the
client/server boundary (e.g. Players.LocalPlayer in a server script),
hiding it from the completion list.


**Value:** 9

### Invalidated

Indicates that the completion is stale because the cursor has moved
outside the item's valid replacement range, hiding it from the completion
list.


**Value:** 10

### PutCursorBeforeEnd

Instructs the editor to move the cursor to just before the nearest
preceding `end` keyword after inserting the given completion, if accepted.


**Value:** 11

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
