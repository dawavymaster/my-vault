---
title: MDN — Unary plus (+)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Unary_plus
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 61a63ce82996ce64bc4c3f44f2a8b31a9be0f1954490d2c37b877321d15b9287
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 269
---

# MDN — Unary plus (+)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [Addition (+)](Web-JavaScript-Reference-Operators-Addition--9a426ec62d.md) · [Decrement (--)](Web-JavaScript-Reference-Operators-Decrement--3feb1687c4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Unary_plus) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/unary_plus/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/unary_plus/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.unary_plus`

## Reference text

The **unary plus (`+`)** operator precedes its operand and evaluates to its
operand but attempts to [convert it into a number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), if it isn't already.

[MDN InteractiveExample — JavaScript Demo: Unary plus (+) operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Unary_plus)

```js interactive-example
const x = 1;
const y = -1;

console.log(+x);
// Expected output: 1

console.log(+y);
// Expected output: -1

console.log(+"");
// Expected output: 0

console.log(+true);
// Expected output: 1

console.log(+false);
// Expected output: 0

console.log(+"hello");
// Expected output: NaN
```

## Syntax

```js-nolint
+x
```

## Description

Although unary negation (`-`) also can convert non-numbers, unary plus is the fastest and preferred way of converting something into a number, because it does not perform any other operations on the number.

Unary plus does the exact same steps as normal [number coercion](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) used by most built-in methods expecting numbers. It can convert string representations of integers and floats, as well as the non-string values `true`, `false`, and `null`. Integers in both decimal and hexadecimal (`0x`-prefixed) formats are supported. Negative numbers are supported (though not for hex). If it cannot parse a particular value, it will evaluate to [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md). Unlike other arithmetic operators, which work with both numbers and [BigInts](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md), using the `+` operator on BigInt values throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).

## Examples

### Usage with numbers

```js
const x = 1;
const y = -1;

console.log(+x);
// 1
console.log(+y);
// -1
```

### Usage with non-numbers

```js-nolint
+true  // 1
+false // 0
+null  // 0
+[]    // 0
+function (val) { return val; } // NaN
+1n    // throws TypeError: Cannot convert BigInt value to number
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Unary_plus)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Unary_plus)

## See also

- [Addition (`+`)](Web-JavaScript-Reference-Operators-Addition--9a426ec62d.md)
- [Subtraction (`-`)](Web-JavaScript-Reference-Operators-Subtraction--08d43110d7.md)
- [Division (`/`)](Web-JavaScript-Reference-Operators-Division--827b11bab2.md)
- [Multiplication (`*`)](Web-JavaScript-Reference-Operators-Multiplication--e2f600bbb3.md)
- [Remainder (`%`)](Web-JavaScript-Reference-Operators-Remainder--e9641bbaf0.md)
- [Exponentiation (`**`)](Web-JavaScript-Reference-Operators-Exponentiation--58bc7b747b.md)
- [Increment (`++`)](Web-JavaScript-Reference-Operators-Increment--902164f0b4.md)
- [Decrement (`--`)](Web-JavaScript-Reference-Operators-Decrement--3feb1687c4.md)
- [Unary negation (`-`)](Web-JavaScript-Reference-Operators-Unary_negation--dbfb9d59b2.md)
