---
title: StudioScriptEditorColorCategories — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/StudioScriptEditorColorCategories.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/StudioScriptEditorColorCategories.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StudioScriptEditorColorCategories

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/StudioScriptEditorColorCategories.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Color categories used to theme the Script Editor in Roblox Studio.


Identifies visual element categories whose colors can be customized in the
Roblox Studio Script Editor theme system. Each value is a distinct syntactic
or UI region in the editor.


## Items

### Default

Fallback foreground color used for script text that does not match any
more specific syntax category.


**Value:** 0

### Operator

Color applied to operator tokens such as `+`, `-`, `*`, `/`, `==`, and
`..` in scripts.


**Value:** 1

### Number

Color applied to numeric literal tokens in scripts.


**Value:** 2

### String

Color applied to string literal tokens, including quoted strings and
long-string literals.


**Value:** 3

### Comment

Color applied to comment tokens (single-line `--` and block `--[[ ]]`
comments) in scripts.


**Value:** 4

### Keyword

Color applied to Luau reserved keywords such as `if`, `then`, `else`,
`do`, `end`, `return`, and `while`.


**Value:** 5

### Builtin

Color applied to Luau built-in functions and standard library identifiers
in scripts.


**Value:** 6

### Method

Color applied to method call identifiers in scripts.


**Value:** 7

### Property

Color applied to property access identifiers (tokens following a `.`
operator) in scripts.


**Value:** 8

### Nil

Color applied to the `nil` literal token in scripts.


**Value:** 9

### Bool

Foreground color used to highlight boolean literals (`true` and `false`)
in scripts.


**Value:** 10

### Function

Color applied to the `function` keyword token in function declarations.


**Value:** 11

### Local

Color applied to the `local` keyword token in local variable and function
declarations.


**Value:** 12

### Self

Color applied to the `self` identifier token in method bodies.


**Value:** 13

### LuauKeyword

Color applied to Luau-specific type annotation keywords such as `type` and
`typeof`.


**Value:** 14

### FunctionName

Color applied to the identifier that names a function in its declaration.


**Value:** 15

### TODO

Color applied to `TODO` markers found inside comments in scripts.


**Value:** 16

### Background

Main background color of the Script Editor canvas.


**Value:** 17

### SelectionText

Foreground color for text within the currently selected range in the
Script Editor.


**Value:** 18

### SelectionBackground

Background highlight color for the currently selected text range in the
Script Editor.


**Value:** 19

### FindSelectionBackground

Background highlight color applied to text ranges matched by a Find or
Replace operation.


**Value:** 20

### MatchingWordBackground

Background highlight color applied to all occurrences of the word under
the cursor when word-highlight is active.


**Value:** 21

### Warning

Color used for warning-severity diagnostic markers and underlines in
scripts.


**Value:** 22

### Error

Color used for error-severity diagnostic markers and underlines in
scripts.


**Value:** 23

### Info

Color used for information-severity diagnostic markers in scripts.


**Value:** 24

### Hint

Color used for hint-severity diagnostic markers in scripts.


**Value:** 25

### Whitespace

Color used to render visible whitespace characters (spaces and tabs) when
that display option is enabled.


**Value:** 26

### ActiveLine

Background highlight color applied to the line that currently contains the
text cursor.


**Value:** 27

### DebuggerCurrentLine

Background highlight color for the line the debugger is currently paused
on.


**Value:** 28

### DebuggerErrorLine

Background highlight color for a line that caused a runtime error during a
debugging session.


**Value:** 29

### Ruler

Color of the vertical column ruler line drawn at the configured
character-width limit in the Script Editor.


**Value:** 30

### Bracket

Color applied to bracket characters such as `(`, `)`, `[`, `]`, `{`, and
`}` in scripts.


**Value:** 31

### Type

Color applied to Luau type name tokens in type annotations and
declarations.


**Value:** 32

### MenuPrimaryText

Primary text color for items listed in autocomplete and context-menu
popups.


**Value:** 33

### MenuSecondaryText

Secondary text color (for example, type annotations or documentation
hints) in autocomplete popups.


**Value:** 34

### MenuSelectedText

Text color of the currently highlighted item in autocomplete and
context-menu popups.


**Value:** 35

### MenuBackground

Background color for autocomplete and context-menu popups in the Script
Editor.


**Value:** 36

### MenuSelectedBackground

Background color of the currently highlighted item in autocomplete and
context-menu popups.


**Value:** 37

### MenuScrollbarBackground

Background color of the scrollbar track inside autocomplete and
context-menu popups.


**Value:** 38

### MenuScrollbarHandle

Color of the scrollbar thumb (handle) inside autocomplete and context-menu
popups.


**Value:** 39

### MenuBorder

Border color for autocomplete and context-menu popups in the Script
Editor.


**Value:** 40

### DocViewCodeBackground

Background color for inline code blocks rendered in the documentation
viewer panel within Studio.


**Value:** 41

### AICOOverlayText

Text color for labels displayed in the AI Code Overlay panel.


**Value:** 42

### AICOOverlayButtonBackground

Background color for AI Code Overlay action buttons in their default
(idle) state.


**Value:** 43

### AICOOverlayButtonBackgroundHover

Background color for AI Code Overlay action buttons when the pointer
hovers over them.


**Value:** 44

### AICOOverlayButtonBackgroundPressed

Background color for AI Code Overlay action buttons while they are being
pressed.


**Value:** 45

### IndentationRuler

Color of the vertical guide lines drawn at each indentation level in the
script editor gutter.


**Value:** 46

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
