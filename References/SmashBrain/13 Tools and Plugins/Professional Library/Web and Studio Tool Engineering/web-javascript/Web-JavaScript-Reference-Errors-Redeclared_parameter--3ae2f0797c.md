---
title: 'MDN — SyntaxError: redeclaration of formal parameter "x"'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Redeclared_parameter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 14e95c2215ddbc6fc0f598c9d6c1c997050199226ba34678358d516e298217ae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — SyntaxError: redeclaration of formal parameter "x"

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Grammar and types](Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md) · [const](Web-JavaScript-Reference-Statements-const--96a2e8d097.md) · [let](Web-JavaScript-Reference-Statements-let--3f91581b25.md) · [var](Web-JavaScript-Reference-Statements-var--473f77edc4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Redeclared_parameter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/redeclared_parameter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/redeclared_parameter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "redeclaration of formal parameter" occurs when the same
variable name occurs as a function parameter and is then redeclared using a
[let](Web-JavaScript-Reference-Statements-let--3f91581b25.md) assignment in a function body again.

## Message

```plain
SyntaxError: Identifier "x" has already been declared (V8-based)
SyntaxError: redeclaration of formal parameter "x" (Firefox)
SyntaxError: Cannot declare a let variable twice: 'x'. (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

The same variable name occurs as a function parameter and is then redeclared using a
[let](Web-JavaScript-Reference-Statements-let--3f91581b25.md) assignment in a function body again. Redeclaring the
same variable within the same function or block scope using `let` is not
allowed in JavaScript.

## Examples

### Redeclared argument

In this case, the variable "arg" redeclares the argument.

```js-nolint example-bad
function f(arg) {
  let arg = "foo";
}

// SyntaxError: redeclaration of formal parameter "arg"
```

If you want to change the value of "arg" in the function body, you can do so, but you
do not need to declare the same variable again. In other words: you can omit the
`let` keyword. If you want to create a new variable, you need to rename it as
conflicts with the function parameter already.

```js example-good
function f(arg) {
  arg = "foo";
}

function g(arg) {
  let bar = "foo";
}
```

## See also

- [let](Web-JavaScript-Reference-Statements-let--3f91581b25.md)
- [const](Web-JavaScript-Reference-Statements-const--96a2e8d097.md)
- [var](Web-JavaScript-Reference-Statements-var--473f77edc4.md)
- [Grammar and types](Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md) guide
