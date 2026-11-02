---
title: CompletionItemKind — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CompletionItemKind.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CompletionItemKind.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CompletionItemKind

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CompletionItemKind.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates the category of a script editor autocomplete suggestion, controlling
its icon and display in the completion list.


Describes the semantic category of an item returned by the Luau Language
Server Protocol (LSP) autocomplete provider. Roblox Studio's script editor
uses this value to select the icon shown next to each completion item and to
apply autocomplete scoring and filtering logic.

This enum mirrors the
[LSP CompletionItemKind specification](https://microsoft.github.io/language-server-protocol/specifications/lsp/3.17/specification/#completionItemKind)
(values 1–25). Plugins that register an autocomplete callback via
[ScriptEditorService:RegisterAutocompleteCallback()](../classes/ScriptEditorService.md) may set the `kind`
field on each `CompletionItem` to one of these values to hint how their
suggestion should be presented.


## Items

### Text

Indicates the completion item represents a plain text suggestion.


**Value:** 1

### Method

Indicates the completion item represents a method on a class or object.


**Value:** 2

### Function

Indicates the completion item represents a function.


**Value:** 3

### Constructor

Indicates the completion item represents a constructor.


**Value:** 4

### Field

Indicates the completion item represents a field within a record or
struct.


**Value:** 5

### Variable

Indicates the completion item represents a variable binding.


**Value:** 6

### Class

Indicates the completion item represents a class or type definition.


**Value:** 7

### Interface

Indicates the completion item represents an interface type.


**Value:** 8

### Module

Indicates the completion item represents a module.


**Value:** 9

### Property

Indicates the completion item represents a property on a class or object.


**Value:** 10

### Unit

Indicates the completion item represents a unit of measurement or a
module-level value.


**Value:** 11

### Value

Indicates the completion item represents a value expression.


**Value:** 12

### Enum

Indicates the completion item represents an enum type.


**Value:** 13

### Keyword

Indicates the completion item represents a language keyword.


**Value:** 14

### Snippet

Indicates the completion item represents an insertable code snippet with
tab stops.


**Value:** 15

### Color

Indicates the completion item represents a color value.


**Value:** 16

### File

Indicates the completion item represents a file reference.


**Value:** 17

### Reference

Indicates the completion item represents a reference to another symbol.


**Value:** 18

### Folder

Indicates the completion item represents a folder or directory.


**Value:** 19

### EnumMember

Indicates the completion item represents an individual enum member value.


**Value:** 20

### Constant

Indicates the completion item represents a constant value.


**Value:** 21

### Struct

Indicates the completion item represents a struct or table type.


**Value:** 22

### Event

Indicates the completion item represents an event.


**Value:** 23

### Operator

Indicates the completion item represents an operator.


**Value:** 24

### TypeParameter

Indicates the completion item represents a generic type parameter.


**Value:** 25

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
