---
title: MDN — Inequality (!=)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Inequality
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9b9bd28efaf0c2b1924acce6f6eeba4387ed1c07ad361e4fc34b7be336354a59
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — Inequality (!=)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Equality (==)](Web-JavaScript-Reference-Operators-Equality--7484a6e17e.md) · [Strict equality (===)](Web-JavaScript-Reference-Operators-Strict_equality--6637625709.md) · [Strict inequality (!==)](Web-JavaScript-Reference-Operators-Strict_inequality--aa100e37b1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Inequality) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/inequality/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/inequality/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.inequality`

## Reference text

The **inequality (`!=`)** operator checks whether its two operands are not
equal, returning a Boolean result.
Unlike the [strict inequality](Web-JavaScript-Reference-Operators-Strict_inequality--aa100e37b1.md) operator,
it attempts to convert and compare operands that are of different types.

[MDN InteractiveExample — JavaScript Demo: Inequality (!=) operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Inequality)

```js interactive-example
console.log(1 != 1);
// Expected output: false

console.log("hello" != "hello");
// Expected output: false

console.log("1" != 1);
// Expected output: false

console.log(0 != false);
// Expected output: false
```

## Syntax

```js-nolint
x != y
```

## Description

The inequality operator checks whether its operands are not equal. It is the negation
of the [equality](Web-JavaScript-Reference-Operators-Equality--7484a6e17e.md)
operator so the following two lines will always give the same result:

```js
x != y;

!(x == y);
```

For details of the comparison algorithm, see the page for the [equality](Web-JavaScript-Reference-Operators-Equality--7484a6e17e.md) operator.

Like the equality operator, the inequality operator will attempt to convert and compare
operands of different types:

```js
3 != "3"; // false
```

To prevent this, and require that different types are considered to be different, use
the [strict inequality](Web-JavaScript-Reference-Operators-Strict_inequality--aa100e37b1.md) operator instead:

```js
3 !== "3"; // true
```

## Examples

### Comparison with no type conversion

```js
1 != 2; // true
"hello" != "hola"; // true

1 != 1; // false
"hello" != "hello"; // false
```

### Comparison with type conversion

```js
"1" != 1; // false
1 != "1"; // false
0 != false; // false
0 != null; // true
0 != undefined; // true
0 != !!null; // false, look at Logical NOT operator
0 != !!undefined; // false, look at Logical NOT operator
null != undefined; // false

const number1 = new Number(3);
const number2 = new Number(3);
number1 != 3; // false
number1 != number2; // true
```

### Comparison of objects

```js
const object1 = {
  key: "value",
};

const object2 = {
  key: "value",
};

console.log(object1 != object2); // true
console.log(object1 != object1); // false
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Inequality)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Inequality)

## See also

- [Equality (`==`)](Web-JavaScript-Reference-Operators-Equality--7484a6e17e.md)
- [Strict equality (`===`)](Web-JavaScript-Reference-Operators-Strict_equality--6637625709.md)
- [Strict inequality (`!==`)](Web-JavaScript-Reference-Operators-Strict_inequality--aa100e37b1.md)
