---
title: MDN — Strict inequality (!==)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Strict_inequality
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d632c95ede5a442f7c53176236dd2d37e4d2478a6c34ca2c9516ff44fa501cbd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 170
---

# MDN — Strict inequality (!==)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Equality (==)](Web-JavaScript-Reference-Operators-Equality--7484a6e17e.md) · [Inequality (!=)](Web-JavaScript-Reference-Operators-Inequality--b39deef53f.md) · [Strict equality (===)](Web-JavaScript-Reference-Operators-Strict_equality--6637625709.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Strict_inequality) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/strict_inequality/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/strict_inequality/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.strict_inequality`

## Reference text

The **strict inequality (`!==`)** operator checks whether its two operands are
not equal, returning a Boolean result. Unlike the [inequality](Web-JavaScript-Reference-Operators-Inequality--b39deef53f.md)
operator, the strict inequality operator always considers operands of different types to
be different.

[MDN InteractiveExample — JavaScript Demo: Strict inequality (!==) operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Strict_inequality)

```js interactive-example
console.log(1 !== 1);
// Expected output: false

console.log("hello" !== "hello");
// Expected output: false

console.log("1" !== 1);
// Expected output: true

console.log(0 !== false);
// Expected output: true
```

## Syntax

```js-nolint
x !== y
```

## Description

The strict inequality operator checks whether its operands are not equal.
It is the negation of the
[strict equality](Web-JavaScript-Reference-Operators-Strict_equality--6637625709.md) operator
so the following two lines will always give the same result:

```js
x !== y;

!(x === y);
```

For details of the comparison algorithm, see the page for the
[strict equality](Web-JavaScript-Reference-Operators-Strict_equality--6637625709.md) operator.

Like the strict equality operator, the strict inequality operator will always consider
operands of different types to be different:

```js
3 !== "3"; // true
```

## Examples

### Comparing operands of the same type

```js
"hello" !== "hello"; // false
"hello" !== "hola"; // true

3 !== 3; // false
3 !== 4; // true

true !== true; // false
true !== false; // true

null !== null; // false
```

### Comparing operands of different types

```js
"3" !== 3; // true
true !== 1; // true
null !== undefined; // true
```

### Comparing objects

```js
const object1 = {
  key: "value",
};

const object2 = {
  key: "value",
};

console.log(object1 !== object2); // true
console.log(object1 !== object1); // false
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Strict_inequality)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Strict_inequality)

## See also

- [Equality (`==`)](Web-JavaScript-Reference-Operators-Equality--7484a6e17e.md)
- [Inequality (`!=`)](Web-JavaScript-Reference-Operators-Inequality--b39deef53f.md)
- [Strict equality (`===`)](Web-JavaScript-Reference-Operators-Strict_equality--6637625709.md)
