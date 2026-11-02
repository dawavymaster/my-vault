---
title: MDN — Increment (++)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Increment
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2b5d28e9cc9fb2c9de2dad3c3c3f8d26a13fd18c4eaa54d0466c08874e063345
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 264
---

# MDN — Increment (++)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [Addition (+)](Web-JavaScript-Reference-Operators-Addition--9a426ec62d.md) · [Assignment (=)](Web-JavaScript-Reference-Operators-Assignment--49d39c3ff1.md) · [Decrement (--)](Web-JavaScript-Reference-Operators-Decrement--3feb1687c4.md) · [Division (/)](Web-JavaScript-Reference-Operators-Division--827b11bab2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Increment) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/increment/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/increment/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.increment`

## Reference text

The **increment (`++`)** operator increments (adds one to) its operand and returns the value before or after the increment, depending on where the operator is placed.

[MDN InteractiveExample — JavaScript Demo: Increment (++) operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Increment)

```js interactive-example
let x = 3;
const y = x++;

console.log(`x:${x}, y:${y}`);
// Expected output: "x:4, y:3"

let a = 3;
const b = ++a;

console.log(`a:${a}, b:${b}`);
// Expected output: "a:4, b:4"
```

## Syntax

```js-nolint
x++
++x
```

## Description

The `++` operator is overloaded for two types of operands: number and [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md). It first [coerces the operand to a numeric value](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) and tests the type of it. It performs BigInt increment if the operand becomes a BigInt; otherwise, it performs number increment.

If used postfix, with operator after operand (for example, `x++`), the increment operator increments and returns the value before incrementing.

If used prefix, with operator before operand (for example, `++x`), the increment operator increments and returns the value after incrementing.

The increment operator can only be applied on operands that are references (variables and object properties; i.e., valid [assignment targets](Web-JavaScript-Reference-Operators-Assignment--49d39c3ff1.md)). `++x` itself evaluates to a value, not a reference, so you cannot chain multiple increment operators together.

```js-nolint example-bad
++(++x); // SyntaxError: Invalid left-hand side expression in prefix operation
```

## Examples

### Postfix increment

```js
let x = 3;
const y = x++;
// x is 4; y is 3

let x2 = 3n;
const y2 = x2++;
// x2 is 4n; y2 is 3n
```

### Prefix increment

```js
let x = 3;
const y = ++x;
// x is 4; y is 4

let x2 = 3n;
const y2 = ++x2;
// x2 is 4n; y2 is 4n
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Increment)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Increment)

## See also

- [Addition (`+`)](Web-JavaScript-Reference-Operators-Addition--9a426ec62d.md)
- [Subtraction (`-`)](Web-JavaScript-Reference-Operators-Subtraction--08d43110d7.md)
- [Division (`/`)](Web-JavaScript-Reference-Operators-Division--827b11bab2.md)
- [Multiplication (`*`)](Web-JavaScript-Reference-Operators-Multiplication--e2f600bbb3.md)
- [Remainder (`%`)](Web-JavaScript-Reference-Operators-Remainder--e9641bbaf0.md)
- [Exponentiation (`**`)](Web-JavaScript-Reference-Operators-Exponentiation--58bc7b747b.md)
- [Decrement (`--`)](Web-JavaScript-Reference-Operators-Decrement--3feb1687c4.md)
- [Unary negation (`-`)](Web-JavaScript-Reference-Operators-Unary_negation--dbfb9d59b2.md)
- [Unary plus (`+`)](Web-JavaScript-Reference-Operators-Unary_plus--395d8a09ee.md)
