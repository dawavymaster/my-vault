---
title: 'MDN — SyntaxError: missing = in const declaration'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Missing_initializer_in_const
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ab4ff9bdf5d79aee278f2579bd3422012b7489cdf30ba4bd5cd7e55564712169
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 260
---

# MDN — SyntaxError: missing = in const declaration

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [const](Web-JavaScript-Reference-Statements-const--96a2e8d097.md) · [let](Web-JavaScript-Reference-Statements-let--3f91581b25.md) · [var](Web-JavaScript-Reference-Statements-var--473f77edc4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Missing_initializer_in_const) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/missing_initializer_in_const/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/missing_initializer_in_const/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "missing = in const declaration" occurs when a const
declaration was not given a value in the same statement (like
`const RED_FLAG;`). You need to provide one
(`const RED_FLAG = true`).

## Message

```plain
SyntaxError: Missing initializer in const declaration (V8-based)
SyntaxError: missing = in const declaration (Firefox)
SyntaxError: Unexpected token ';'. const declared variable 'x' must have an initializer. (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

A constant is a value that cannot be altered by the program during normal execution. It
cannot change through re-assignment, and it can't be redeclared. In JavaScript,
constants are declared using the
[`const`](Web-JavaScript-Reference-Statements-const--96a2e8d097.md)
keyword. An initializer for a constant is required; that is, you must specify its value
in the same statement in which it's declared (which makes sense, given that it can't be
changed later).

## Examples

### Missing const initializer

Unlike `var` or `let`, you must specify a value for a
`const` declaration. This throws:

```js-nolint example-bad
const COLUMNS;
// SyntaxError: missing = in const declaration
```

### Fixing the error

There are multiple options to fix this error. Check what was intended to be achieved
with the constant in question.

#### Adding a constant value

Specify the constant value in the same statement in which it's declared:

```js example-good
const COLUMNS = 80;
```

#### `const`, `let` or `var`?

Do not use `const` if you weren't meaning to declare a constant. Maybe you
meant to declare a block-scoped variable with
[`let`](Web-JavaScript-Reference-Statements-let--3f91581b25.md) or
global variable with
[`var`](Web-JavaScript-Reference-Statements-var--473f77edc4.md). Both
don't require an initial value.

```js example-good
let columns;
```

## See also

- [`const`](Web-JavaScript-Reference-Statements-const--96a2e8d097.md)
- [`let`](Web-JavaScript-Reference-Statements-let--3f91581b25.md)
- [`var`](Web-JavaScript-Reference-Statements-var--473f77edc4.md)
