---
title: 'MDN — SyntaxError: a declaration in the head of a for-of loop can''t have
  an initializer'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Invalid_for-of_initializer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 22b9e598bf5dbfc51d4e2c4725a77bcd73553493dd2b30e448f18315867491a9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 205
---

# MDN — SyntaxError: a declaration in the head of a for-of loop can't have an initializer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [for](Web-JavaScript-Reference-Statements-for--16c4536db3.md) · [for...in](Web-JavaScript-Reference-Statements-for-in--2224c69633.md) · [for...of](Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Invalid_for-of_initializer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/invalid_for-of_initializer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/invalid_for-of_initializer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "a declaration in the head of a for-of loop can't have an initializer" occurs when the head of a [for...of](Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md) loop contains an initializer expression such as `for (const i = 0 of iterable)`. This is not allowed in for-of loops.

## Message

```plain
SyntaxError: for-of loop variable declaration may not have an initializer. (V8-based)
SyntaxError: a declaration in the head of a for-of loop can't have an initializer (Firefox)
SyntaxError: Cannot assign to the loop variable inside a for-of loop header. (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

The head of a [for...of](Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md) loop contains an initializer expression. That is, a variable is declared and assigned a value `for (const i = 0 of iterable)`. This is not allowed in for-of loops. You might want a [`for`](Web-JavaScript-Reference-Statements-for--16c4536db3.md) loop that does allow an initializer.

## Examples

### Invalid for-of loop

```js-nolint example-bad
const iterable = [10, 20, 30];

for (const value = 50 of iterable) {
  console.log(value);
}

// SyntaxError: a declaration in the head of a for-of loop can't
// have an initializer
```

### Valid for-of loop

You need to remove the initializer (`value = 50`) in the head of the `for-of` loop. Maybe you intended to make 50 an offset value, in that case you could add it to the loop body, for example.

```js example-good
const iterable = [10, 20, 30];

for (let value of iterable) {
  value += 50;
  console.log(value);
}
// 60
// 70
// 80
```

## See also

- [`for...of`](Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md)
- [`for...in`](Web-JavaScript-Reference-Statements-for-in--2224c69633.md)
- [`for`](Web-JavaScript-Reference-Statements-for--16c4536db3.md)
