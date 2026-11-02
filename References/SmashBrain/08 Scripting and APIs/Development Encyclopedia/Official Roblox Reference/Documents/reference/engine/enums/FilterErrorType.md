---
title: FilterErrorType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/FilterErrorType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FilterErrorType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FilterErrorType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FilterErrorType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Identifies the category of a parse or validation error produced by the Studio
Explorer filter expression engine.


[FilterErrorType](FilterErrorType.md) classifies each `FilterError` returned when the Studio
Explorer filter bar cannot parse or validate a filter expression. A
`FilterError` carries the type alongside the source range and human-readable
message so tooling can distinguish failure categories programmatically.

Values fall into three groups:

- **Lexer errors** — the raw character stream cannot be tokenized.
- **Parser errors** — a valid token stream forms an invalid expression tree.
- **Bespoke-filter and property errors** — the expression is syntactically
  valid but semantically incorrect (unknown property, unsupported type, bad
  operator, and similar).


## Items

### BackslashNotEscapingAnything

A backslash at the end of a quoted string has nothing after it to escape.


**Value:** 0

### BadBespokeFilter

A recognized bespoke filter keyword (such as `classname:`) is missing its
required value, or a `query:` expression contains an invalid query string.


**Value:** 1

### BadName

An unexpected token was encountered where a name or identifier was
expected.


**Value:** 2

### IncompleteOr

Reserved error code for an incomplete `or` expression; currently not
emitted by the filter engine.


**Value:** 3

### IncompleteParenthesis

An opening parenthesis `(` in the filter expression has no matching
closing parenthesis `)`.


**Value:** 4

### InvalidDoubleStar

A `**` wildcard token directly follows a `*` wildcard in a dotted name
path (for example, `A.*.**.X`), which is not allowed.


**Value:** 5

### InvalidTilde

A lone `~` character was found that is not part of the `~=` not-equal
operator.


**Value:** 6

### PropertyBadOperator

A comparison operator other than `=` or `~=` was used with a property type
that only supports equality comparisons.


**Value:** 7

### PropertyDoesNotExist

The named property does not exist on any reflected class known to the
filter engine.


**Value:** 8

### PropertyInvalidField

A sub-field index (such as `.W`) was used with a vector or color property
that does not have a field by that name.


**Value:** 9

### PropertyInvalidValue

The value string provided for a property comparison cannot be parsed into
the expected type for that property (for example, `Locked=notabool`).


**Value:** 10

### PropertyUnsupportedFields

A sub-field index was used with a property type that does not support
field access (for example, `Locked.X=true`).


**Value:** 11

### PropertyUnsupportedProperty

The named property exists but its type is not supported by the filter
engine (for example, complex datatypes such as `CFrame` or `TweenInfo`).


**Value:** 12

### UnexpectedNameIndex

A `.` in a dotted name path is not followed by a valid name, number, or
wildcard token.


**Value:** 13

### UnexpectedToken

A token that cannot be a value (such as an operator) appears where a value
is expected after a comparison operator.


**Value:** 14

### UnfinishedBinaryOperator

An `and` or `or` binary operator appears with no right-hand operand.


**Value:** 15

### UnfinishedQuote

A quoted string was opened but not closed before the end of the filter
input.


**Value:** 16

### UnknownBespokeFilter

A `name:value` token uses a keyword that is not a recognized bespoke
filter type (for example, `foo:Bar`).


**Value:** 17

### WildcardInProperty

A wildcard (`*` or `**`) appears in the property portion of a dotted
expression where a concrete property name is required.


**Value:** 18

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
