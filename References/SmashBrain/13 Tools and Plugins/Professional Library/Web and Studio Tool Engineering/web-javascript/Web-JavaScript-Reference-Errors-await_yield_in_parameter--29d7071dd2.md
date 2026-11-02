---
title: 'MDN — SyntaxError: await/yield expression can''t be used in parameter'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/await_yield_in_parameter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 635bb4fd1d626aabca751a3f3f37034200c14a7c560d64578d1b7903ae80f87d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 218
---

# MDN — SyntaxError: await/yield expression can't be used in parameter

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Default parameters](Web-JavaScript-Reference-Functions-Default_parameters--610738ef18.md) · [Nullish coalescing assignment (??=)](Web-JavaScript-Reference-Operators-Nullish_coalescing_assignment--829ab4320d.md) · [await](Web-JavaScript-Reference-Operators-await--a592a78f72.md) · [yield](Web-JavaScript-Reference-Operators-yield--a7531ad823.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/await_yield_in_parameter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/await_yield_in_parameter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/await_yield_in_parameter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "await expression can't be used in parameter" or "yield expression can't be used in parameter" occurs when the [default parameter](Web-JavaScript-Reference-Functions-Default_parameters--610738ef18.md) expression contains the [await](Web-JavaScript-Reference-Operators-await--a592a78f72.md) or [yield](Web-JavaScript-Reference-Operators-yield--a7531ad823.md) keyword and has the effect of pausing default parameter evaluation.

## Message

```plain
SyntaxError: Illegal await-expression in formal parameters of async function (V8-based)
SyntaxError: await expression can't be used in parameter (Firefox)
SyntaxError: Cannot use 'await' within a parameter default expression. (Safari)

SyntaxError: Yield expression not allowed in formal parameter (V8-based)
SyntaxError: yield expression can't be used in parameter (Firefox)
SyntaxError: Unexpected keyword 'yield'. Cannot use yield expression within parameters. (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

The default expression must be able to evaluate _synchronously_. If it contains an `await` or `yield` expression, it will pause the evaluation of the default expression, which is not allowed.

> [!NOTE]
> This error is only generated when `await` or `yield` are valid operators in this function context. Otherwise, `await` or `yield` would be parsed as an identifier, and either not cause an error, or cause an error like "reserved identifier", or "unexpected token" if there's an expression following it.

## Examples

### Invalid cases

```js example-bad
function *gen(a = yield 1) {}

async function f(a = await Promise.resolve(1)) {}
```

### Valid cases

You can use the [nullish coalescing assignment](Web-JavaScript-Reference-Operators-Nullish_coalescing_assignment--829ab4320d.md) to provide a default value instead. If you want to treat `null` and `undefined` differently, you would need to use a condition.

```js example-good
function* gen(a) {
  a ??= yield 1;
}

async function f(a) {
  a ??= await Promise.resolve(1);
}
```

You are also allowed to use `await` or `yield` if the expression is contained in a function expression of the initializer and would not pause the evaluation of the default expression.

```js example-good
async function f(a = (async () => await Promise.resolve(1))()) {}
```

## See also

- [Default parameters](Web-JavaScript-Reference-Functions-Default_parameters--610738ef18.md)
- [await](Web-JavaScript-Reference-Operators-await--a592a78f72.md)
- [yield](Web-JavaScript-Reference-Operators-yield--a7531ad823.md)
