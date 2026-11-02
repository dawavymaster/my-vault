---
title: LexemeType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/LexemeType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/LexemeType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# LexemeType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/LexemeType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Identifies the category of a token produced when the Studio Explorer filter
bar lexes a filter expression.


Studio-only Explorer filter lexer token kinds — not used by experience
scripts. Classifies each token produced while tokenizing text in the Studio
Explorer filter search bar. The lexer assigns one of these categories to every
token; the parser builds an expression tree that the filter evaluates against
the Explorer hierarchy.


## Items

### Eof

End-of-input token emitted when the lexer reaches the end of the filter
string.


**Value:** 0

### Name

An unquoted identifier token, such as an instance name or property key in
a filter expression.


**Value:** 1

### QuotedString

A string literal token delimited by single (`'`) or double (`"`) quotes,
with backslash escape support.


**Value:** 2

### Number

A numeric literal token representing an integer or decimal value used in a
comparison.


**Value:** 3

### And

The case-insensitive keyword `and`, used to combine filter conditions with
logical AND.


**Value:** 4

### Or

The case-insensitive keyword `or`, used to combine filter conditions with
logical OR.


**Value:** 5

### Equal

The equality comparison operator, matched as `=` or `==` in a filter
expression.


**Value:** 6

### TildeEqual

The not-equal comparison operator (`~=`).


**Value:** 7

### GreaterThan

The greater-than comparison operator (`>`).


**Value:** 8

### GreaterThanEqual

The greater-than-or-equal comparison operator (`>=`).


**Value:** 9

### LessThan

The less-than comparison operator (`<`).


**Value:** 10

### LessThanEqual

The less-than-or-equal comparison operator (`<=`).


**Value:** 11

### Colon

The colon character (`:`), used as a separator in filter expressions such
as `ClassName:PropertyName`.


**Value:** 12

### Dot

The dot character (`.`), used to navigate nested property paths in a
filter expression.


**Value:** 13

### LeftParenthesis

The opening parenthesis character (`(`), used to begin a grouped
subexpression in a filter.


**Value:** 14

### RightParenthesis

The closing parenthesis character (`)`), used to end a grouped
subexpression in a filter.


**Value:** 15

### Star

The single wildcard character (`*`), used to match any single name segment
in a filter path.


**Value:** 16

### DoubleStar

The double wildcard token (`**`), which matches any number of path
segments recursively across the instance hierarchy.


**Value:** 17

### ReservedSpecial

A character that is syntactically recognized but has no defined meaning in
the current filter grammar.


**Value:** 18

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
