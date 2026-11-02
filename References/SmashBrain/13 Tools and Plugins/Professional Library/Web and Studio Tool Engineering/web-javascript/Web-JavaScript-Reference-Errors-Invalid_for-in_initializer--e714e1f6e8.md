---
title: 'MDN — SyntaxError: for-in loop head declarations may not have initializers'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Invalid_for-in_initializer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ee21e863262de6a2c18ea5be8a0d59118ec7fc921625d4e010bd3dd2c7c053e9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 302
---

# MDN — SyntaxError: for-in loop head declarations may not have initializers

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [for](Web-JavaScript-Reference-Statements-for--16c4536db3.md) · [for...in](Web-JavaScript-Reference-Statements-for-in--2224c69633.md) · [for...of](Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md) · [Strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Invalid_for-in_initializer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/invalid_for-in_initializer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/invalid_for-in_initializer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md)-only exception
"for-in loop head declarations may not have initializers"
occurs when the head of a [for...in](Web-JavaScript-Reference-Statements-for-in--2224c69633.md) contains
an initializer expression, such as `for (var i = 0 in obj)`. This is not
allowed in for-in loops in strict mode. In addition, lexical declarations with initializers like `for (const i = 0 in obj)` are not allowed outside strict mode either.

## Message

```plain
SyntaxError: for-in loop variable declaration may not have an initializer. (V8-based)
SyntaxError: for-in loop head declarations may not have initializers (Firefox)
SyntaxError: a lexical declaration in the head of a for-in loop can't have an initializer (Firefox)
SyntaxError: Cannot assign to the loop variable inside a for-in loop header. (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError).

## What went wrong?

The head of a [for...in](Web-JavaScript-Reference-Statements-for-in--2224c69633.md) loop contains an initializer expression.
That is, a variable is declared and assigned a value `for (var i = 0 in obj)`.
In non-strict mode, this head declaration is silently ignored and behaves like `for (var i in obj)`.
In [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md), however, a `SyntaxError` is thrown. In addition, lexical declarations with initializers like `for (const i = 0 in obj)` are not allowed outside strict mode either, and will always produce a `SyntaxError`.

## Examples

This example throws a `SyntaxError`:

```js-nolint example-bad
const obj = { a: 1, b: 2, c: 3 };

for (const i = 0 in obj) {
  console.log(obj[i]);
}

// SyntaxError: for-in loop head declarations may not have initializers
```

### Valid for-in loop

You can remove the initializer (`i = 0`) in the head of the for-in loop.

```js example-good
const obj = { a: 1, b: 2, c: 3 };

for (const i in obj) {
  console.log(obj[i]);
}
```

### Array iteration

The for...in loop [shouldn't be used for Array iteration](Web-JavaScript-Reference-Statements-for-in--2224c69633.md).
Did you intend to use a [`for`](Web-JavaScript-Reference-Statements-for--16c4536db3.md) loop
instead of a `for-in` loop to iterate an [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)? The
`for` loop allows you to set an initializer then as well:

```js example-good
const arr = ["a", "b", "c"];

for (let i = 2; i < arr.length; i++) {
  console.log(arr[i]);
}

// "c"
```

## See also

- [`for...in`](Web-JavaScript-Reference-Statements-for-in--2224c69633.md)
- [`for...of`](Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md)
- [`for`](Web-JavaScript-Reference-Statements-for--16c4536db3.md)
