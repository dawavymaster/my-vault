---
title: MDN — Multiplication (*)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Multiplication
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d6528b357febcc1bffa42dd6dd7a8f43bb55aa63881b49a4149bfeddae8a6eec
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 207
---

# MDN — Multiplication (*)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [Addition (+)](Web-JavaScript-Reference-Operators-Addition--9a426ec62d.md) · [Decrement (--)](Web-JavaScript-Reference-Operators-Decrement--3feb1687c4.md) · [Division (/)](Web-JavaScript-Reference-Operators-Division--827b11bab2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Multiplication) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/multiplication/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/multiplication/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.multiplication`

## Reference text

The **multiplication (`*`)** operator produces the product of the operands.

[MDN InteractiveExample — JavaScript Demo: Multiplication (*) operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Multiplication)

```js interactive-example
console.log(3 * 4);
// Expected output: 12

console.log(-3 * 4);
// Expected output: -12

console.log("3" * 2);
// Expected output: 6

console.log("foo" * 2);
// Expected output: NaN
```

## Syntax

```js-nolint
x * y
```

## Description

The `*` operator is overloaded for two types of operands: number and [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md). It first [coerces both operands to numeric values](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) and tests the types of them. It performs BigInt multiplication if both operands become BigInts; otherwise, it performs number multiplication. A [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) is thrown if one operand becomes a BigInt but the other becomes a number.

## Examples

### Multiplication using numbers

```js
2 * 2; // 4
-2 * 2; // -4

Infinity * 0; // NaN
Infinity * Infinity; // Infinity
```

Other non-BigInt values are coerced to numbers:

```js
"foo" * 2; // NaN
"2" * 2; // 4
```

### Multiplication using BigInts

```js
2n * 2n; // 4n
-2n * 2n; // -4n
```

You cannot mix BigInt and number operands in multiplication.

```js example-bad
2n * 2; // TypeError: Cannot mix BigInt and other types, use explicit conversions
2 * 2n; // TypeError: Cannot mix BigInt and other types, use explicit conversions
```

To do multiplication with a BigInt and a non-BigInt, convert either operand:

```js
2n * BigInt(2); // 4n
Number(2n) * 2; // 4
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Multiplication)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Multiplication)

## See also

- [Addition (`+`)](Web-JavaScript-Reference-Operators-Addition--9a426ec62d.md)
- [Subtraction (`-`)](Web-JavaScript-Reference-Operators-Subtraction--08d43110d7.md)
- [Division (`/`)](Web-JavaScript-Reference-Operators-Division--827b11bab2.md)
- [Remainder (`%`)](Web-JavaScript-Reference-Operators-Remainder--e9641bbaf0.md)
- [Exponentiation (`**`)](Web-JavaScript-Reference-Operators-Exponentiation--58bc7b747b.md)
- [Increment (`++`)](Web-JavaScript-Reference-Operators-Increment--902164f0b4.md)
- [Decrement (`--`)](Web-JavaScript-Reference-Operators-Decrement--3feb1687c4.md)
- [Unary negation (`-`)](Web-JavaScript-Reference-Operators-Unary_negation--dbfb9d59b2.md)
- [Unary plus (`+`)](Web-JavaScript-Reference-Operators-Unary_plus--395d8a09ee.md)
