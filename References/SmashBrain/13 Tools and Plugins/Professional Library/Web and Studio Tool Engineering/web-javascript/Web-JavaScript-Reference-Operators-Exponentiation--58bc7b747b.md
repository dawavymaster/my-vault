---
title: MDN — Exponentiation (**)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Exponentiation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e40e1af37f6ec496c72b176895e83f288dc41142d1e26bc01a0bf141a6586ed9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 626
---

# MDN — Exponentiation (**)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [SyntaxError: unparenthesized unary expression can't appear on the left-hand side of '**'](Web-JavaScript-Reference-Errors-Unparenthesized_unary_expr_lhs_ex--4f3783b719.md) · [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [Math.pow()](Web-JavaScript-Reference-Global_Objects-Math-pow--f10d9614e5.md) · [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Exponentiation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/exponentiation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/exponentiation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.exponentiation`

## Reference text

The **exponentiation (`**`)** operator returns the result of raising the first operand to the power of the second operand. It is equivalent to [Math.pow()](Web-JavaScript-Reference-Global_Objects-Math-pow--f10d9614e5.md), except it also accepts [BigInts](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) as operands.

[MDN InteractiveExample — JavaScript Demo: Exponentiation (**) operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Exponentiation)

```js interactive-example
console.log(3 ** 4);
// Expected output: 81

console.log(10 ** -2);
// Expected output: 0.01

console.log(2 ** (3 ** 2));
// Expected output: 512

console.log((2 ** 3) ** 2);
// Expected output: 64
```

## Syntax

```js-nolint
x ** y
```

## Description

The `**` operator is overloaded for two types of operands: number and [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md). It first [coerces both operands to numeric values](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) and tests the types of them. It performs BigInt exponentiation if both operands become BigInts; otherwise, it performs number exponentiation. A [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) is thrown if one operand becomes a BigInt but the other becomes a number.

For both numbers and BigInts, `0` raised to a positive power returns `0`, and `0` raised to a power of `0` returns `1`. For numbers, `0` raised to a negative number returns `Infinity`, while `-0` raised to a negative number returns `-Infinity`.

`NaN ** 0` (and the equivalent `Math.pow(NaN, 0)`) is the only case where [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) doesn't propagate through mathematical operations — it returns `1` despite the operand being `NaN`. In addition, the behavior where `base` is 1 and `exponent` is non-finite (±Infinity or `NaN`) is different from IEEE 754, which specifies that the result should be 1, whereas JavaScript returns `NaN` to preserve backward compatibility with its original behavior.

For BigInt exponentiation, a [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) is thrown if the exponent `y` is negative. This is because any negative exponent would likely result in a value between 0 and 1 (unless the base is `1`, `-1`, or `0`), which is rounded to zero, and is likely a developer mistake.

The exponentiation operator is [right-associative](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md): `a ** b ** c` is equal to `a ** (b ** c)`.

In most languages, such as PHP, Python, and others that have an exponentiation operator (`**`), the exponentiation operator is defined to have a higher precedence than unary operators, such as unary `+` and unary `-`, but there are a few exceptions. For example, in Bash, the `**` operator is defined to have a lower precedence than unary operators.

In JavaScript, it is impossible to write an ambiguous exponentiation expression. That is, you cannot put a unary operator (with [precedence 14](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md), including `+`/`-`/`~`/`!`/`++`/`--`/`delete`/`void`/`typeof`/`await`) immediately before the base number; [doing so will cause a SyntaxError](Web-JavaScript-Reference-Errors-Unparenthesized_unary_expr_lhs_ex--4f3783b719.md).

For example, `-2 ** 2` is 4 in Bash, but is -4 in other languages (such as Python). This is invalid in JavaScript, as the operation is ambiguous. You have to parenthesize either side — for example, as `-(2 ** 2)` — to make the intention unambiguous.

Note that some programming languages use the caret symbol `^` for exponentiation, but JavaScript uses that symbol for the [bitwise XOR operator](Web-JavaScript-Reference-Operators-Bitwise_XOR--a4c5a64d70.md).

## Examples

### Exponentiation using numbers

```js
2 ** 3; // 8
3 ** 2; // 9
3 ** 2.5; // 15.588457268119896
10 ** -1; // 0.1
2 ** 1024; // Infinity
NaN ** 2; // NaN
NaN ** 0; // 1
1 ** Infinity; // NaN
```

Other non-BigInt values are coerced to numbers:

```js
2 ** "3"; // 8
2 ** "hello"; // NaN
```

### Exponentiation using BigInts

```js
2n ** 3n; // 8n
2n ** 1024n; // A very large number, but not Infinity
```

You cannot mix BigInt and number operands in exponentiation.

```js example-bad
2n ** 2; // TypeError: Cannot mix BigInt and other types, use explicit conversions
2 ** 2n; // TypeError: Cannot mix BigInt and other types, use explicit conversions
```

To do exponentiation with a BigInt and a non-BigInt, convert either operand:

```js
2n ** BigInt(2); // 4n
Number(2n) ** 2; // 4
```

### Associativity

```js-nolint
2 ** 3 ** 2; // 512
2 ** (3 ** 2); // 512
(2 ** 3) ** 2; // 64
```

### Usage with unary operators

To invert the sign of the result of an exponentiation expression:

```js
-(2 ** 2); // -4
```

To force the base of an exponentiation expression to be a negative number:

```js
(-2) ** 2; // 4
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Exponentiation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Exponentiation)

## See also

- [Addition (`+`)](Web-JavaScript-Reference-Operators-Addition--9a426ec62d.md)
- [Subtraction (`-`)](Web-JavaScript-Reference-Operators-Subtraction--08d43110d7.md)
- [Division (`/`)](Web-JavaScript-Reference-Operators-Division--827b11bab2.md)
- [Multiplication (`*`)](Web-JavaScript-Reference-Operators-Multiplication--e2f600bbb3.md)
- [Remainder (`%`)](Web-JavaScript-Reference-Operators-Remainder--e9641bbaf0.md)
- [Increment (`++`)](Web-JavaScript-Reference-Operators-Increment--902164f0b4.md)
- [Decrement (`--`)](Web-JavaScript-Reference-Operators-Decrement--3feb1687c4.md)
- [Unary negation (`-`)](Web-JavaScript-Reference-Operators-Unary_negation--dbfb9d59b2.md)
- [Unary plus (`+`)](Web-JavaScript-Reference-Operators-Unary_plus--395d8a09ee.md)
