---
title: 'MDN — Warning: unreachable code after return statement'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Stmt_after_return
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 003881ea97d4af333f2453dedf778b4989e361a97396ab3e93540a551863dc60
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 184
---

# MDN — Warning: unreachable code after return statement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Lexical grammar](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) · [break](Web-JavaScript-Reference-Statements-break--1b14450b49.md) · [function](Web-JavaScript-Reference-Statements-function--10e92f578e.md) · [return](Web-JavaScript-Reference-Statements-return--f386cc4c1c.md) · [throw](Web-JavaScript-Reference-Statements-throw--196c6c821b.md) · [var](Web-JavaScript-Reference-Statements-var--473f77edc4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Stmt_after_return) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/stmt_after_return/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/stmt_after_return/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript warning "unreachable code after return statement" occurs when using an
expression after a [return](Web-JavaScript-Reference-Statements-return--f386cc4c1c.md) statement, or when using a
semicolon-less return statement but including an expression directly after.

## Message

```plain
Warning: unreachable code after return statement (Firefox)
```

## Error type

Warning

## What went wrong?

Unreachable code after a return statement might occur in these situations:

- When using an expression after a [return](Web-JavaScript-Reference-Statements-return--f386cc4c1c.md)
  statement, or
- when using a semicolon-less return statement but including an expression directly
  after.

When an expression exists after a valid `return` statement, a warning is
given to indicate that the code after the `return` statement is unreachable,
meaning it can never be run.

Why should I have semicolons after `return` statements? In the case of
semicolon-less `return` statements, it can be unclear whether the developer
intended to return the statement on the following line, or to stop execution and return.
The warning indicates that there is ambiguity in the way the `return`
statement is written.

Warnings will not be shown for semicolon-less returns if these statements follow it:

- [throw](Web-JavaScript-Reference-Statements-throw--196c6c821b.md)
- [break](Web-JavaScript-Reference-Statements-break--1b14450b49.md)
- [var](Web-JavaScript-Reference-Statements-var--473f77edc4.md)
- [function](Web-JavaScript-Reference-Statements-function--10e92f578e.md)

## Examples

### Invalid cases

```js-nolint example-bad
function f() {
  let x = 3;
  x += 4;
  return x;   // return exits the function immediately
  x -= 3;     // so this line will never run; it is unreachable
}

function g() {
  return     // this is treated like `return;`
    3 + 4;   // so the function returns, and this line is never reached
}
```

### Valid cases

```js-nolint example-good
function f() {
  let x = 3;
  x += 4;
  x -= 3;
  return x; // OK: return after all other statements
}

function g() {
  return 3 + 4 // OK: semicolon-less return with expression on the same line
}
```

## See also

- [Automatic semicolon insertion](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md)
