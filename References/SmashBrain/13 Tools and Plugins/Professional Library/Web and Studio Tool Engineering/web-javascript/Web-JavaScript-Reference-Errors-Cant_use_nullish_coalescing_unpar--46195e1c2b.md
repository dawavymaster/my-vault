---
title: 'MDN — SyntaxError: cannot use ?? unparenthesized within || and && expressions'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Cant_use_nullish_coalescing_unparenthesized
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4b2dddbbc4b12b5535bf3e6886a099590e119a7aab25586e8cc51fcf4d8372f8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 202
---

# MDN — SyntaxError: cannot use ?? unparenthesized within || and && expressions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Logical AND (&&)](Web-JavaScript-Reference-Operators-Logical_AND--c681e78866.md) · [Logical OR (||)](Web-JavaScript-Reference-Operators-Logical_OR--e6c0611adb.md) · [Nullish coalescing operator (??)](Web-JavaScript-Reference-Operators-Nullish_coalescing--471f7965c2.md) · [Operator precedence](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md) · [Optional chaining (?.)](Web-JavaScript-Reference-Operators-Optional_chaining--a9fde0c70f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Cant_use_nullish_coalescing_unparenthesized) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/cant_use_nullish_coalescing_unparenthesized/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/cant_use_nullish_coalescing_unparenthesized/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "cannot use `??` unparenthesized within `||` and `&&` expressions" occurs when a [nullish coalescing operator](Web-JavaScript-Reference-Operators-Nullish_coalescing--471f7965c2.md) is used with a [logical OR](Web-JavaScript-Reference-Operators-Logical_OR--e6c0611adb.md) or [logical AND](Web-JavaScript-Reference-Operators-Logical_AND--c681e78866.md) in the same expression without parentheses.

## Message

```plain
SyntaxError: Unexpected token '??' (V8-based)
SyntaxError: cannot use `??` unparenthesized within `||` and `&&` expressions (Firefox)
SyntaxError: Unexpected token '??'. Coalescing and logical operators used together in the same expression; parentheses must be used to disambiguate. (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

The [operator precedence](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md) chain looks like this:

```plain
|   >   &&   >   ||   >   =
|   >   ??   >   =
```

However, the precedence _between_ `??` and `&&`/`||` is intentionally undefined, because the short circuiting behavior of logical operators can make the expression's evaluation counter-intuitive. Therefore, the following combinations are all syntax errors, because the language doesn't know how to parenthesize the operands:

```js-nolint example-bad
a ?? b || c;
a || b ?? c;
a ?? b && c;
a && b ?? c;
```

Instead, make your intent clear by parenthesizing either side explicitly:

```js example-good
(a ?? b) || c;
a ?? (b && c);
```

## Examples

When migrating legacy code that uses `||` and `&&` for guarding against `null` or `undefined`, you may often convert it partially:

```js-nolint example-bad
function getId(user, fallback) {
  // Previously: user && user.id || fallback
  return user && user.id ?? fallback; // SyntaxError: cannot use `??` unparenthesized within `||` and `&&` expressions
}
```

Instead, consider parenthesizing the `&&`:

```js
function getId(user, fallback) {
  return (user && user.id) ?? fallback;
}
```

Even better, consider using [optional chaining](Web-JavaScript-Reference-Operators-Optional_chaining--a9fde0c70f.md) instead of `&&`:

```js example-good
function getId(user, fallback) {
  return user?.id ?? fallback;
}
```

## See also

- [Issue about nullish coalescing precedence](https://github.com/tc39/proposal-nullish-coalescing/issues/15) in the TC39 nullish-coalescing proposal
- [Nullish coalescing operator (`??`)](Web-JavaScript-Reference-Operators-Nullish_coalescing--471f7965c2.md)
- [Operator precedence](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md)
