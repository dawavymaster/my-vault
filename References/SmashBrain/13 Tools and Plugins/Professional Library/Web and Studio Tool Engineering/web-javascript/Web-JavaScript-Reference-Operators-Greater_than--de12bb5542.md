---
title: MDN — Greater than (>)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Greater_than
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8f9e856765df5cae70c372fad90a4bf8cdfc573628ba0088ae3443132464015b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — Greater than (>)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Greater than or equal (>=)](Web-JavaScript-Reference-Operators-Greater_than_or_equal--1d3ad5194c.md) · [Less than (<)](Web-JavaScript-Reference-Operators-Less_than--435f759de9.md) · [Less than or equal (<=)](Web-JavaScript-Reference-Operators-Less_than_or_equal--df7e19665c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Greater_than) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/greater_than/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/greater_than/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.greater_than`

## Reference text

The **greater than (`>`)** operator returns `true` if the left
operand is greater than the right operand, and `false` otherwise.

[MDN InteractiveExample — JavaScript Demo: Greater than (>) operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Greater_than)

```js interactive-example
console.log(5 > 3);
// Expected output: true

console.log(3 > 3);
// Expected output: false

// Compare bigint to number
console.log(3n > 5);
// Expected output: false

console.log("ab" > "aa");
// Expected output: true
```

## Syntax

```js-nolint
x > y
```

## Description

The operands are compared using the same algorithm as the [Less than](Web-JavaScript-Reference-Operators-Less_than--435f759de9.md) operator, except the two operands are swapped. `x > y` is generally equivalent to `y < x`, except that `x > y` coerces `x` to a primitive before `y`, while `y < x` coerces `y` to a primitive before `x`. Because coercion may have side effects, the order of the operands may matter.

## Examples

### String to string comparison

```js
"a" > "b"; // false
"a" > "a"; // false
"a" > "3"; // true
```

### String to number comparison

```js
"5" > 3; // true
"3" > 3; // false
"3" > 5; // false

"hello" > 5; // false
5 > "hello"; // false

"5" > 3n; // true
"3" > 5n; // false
```

### Number to Number comparison

```js
5 > 3; // true
3 > 3; // false
3 > 5; // false
```

### Number to BigInt comparison

```js
5n > 3; // true
3 > 5n; // false
```

### Comparing Boolean, null, undefined, NaN

```js
true > false; // true
false > true; // false

true > 0; // true
true > 1; // false

null > 0; // false
1 > null; // true

undefined > 3; // false
3 > undefined; // false

3 > NaN; // false
NaN > 3; // false
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Greater_than)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Greater_than)

## See also

- [Greater than or equal (`>=`)](Web-JavaScript-Reference-Operators-Greater_than_or_equal--1d3ad5194c.md)
- [Less than (`<`)](Web-JavaScript-Reference-Operators-Less_than--435f759de9.md)
- [Less than or equal (`<=`)](Web-JavaScript-Reference-Operators-Less_than_or_equal--df7e19665c.md)
