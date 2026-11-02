---
title: MDN — Logical AND (&&)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_AND
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5fdbe9b26bdc71dab67d6130643548243a1d246022543fca0243cef6491dffab
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 424
---

# MDN — Logical AND (&&)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) · [Boolean() constructor](Web-JavaScript-Reference-Global_Objects-Boolean-Boolean--0b0a589725.md) · [Logical NOT (!)](Web-JavaScript-Reference-Operators-Logical_NOT--85464ab4c7.md) · [Operator precedence](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_AND) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/logical_and/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/logical_and/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.logical_and`

## Reference text

The **logical AND (`&&`)** (logical conjunction) operator for a set of boolean operands will be `true` if and only if all the operands are `true`. Otherwise it will be `false`.

More generally, the operator returns the value of the first [falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) operand encountered when evaluating from left to right, or the value of the last operand if they are all [truthy](https://developer.mozilla.org/en-US/docs/Glossary/truthy).

[MDN InteractiveExample — JavaScript Demo: Logical AND (&&) operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_AND)

```js interactive-example
const a = 3;
const b = -2;

console.log(a > 0 && b > 0);
// Expected output: false
```

## Syntax

```js-nolint
x && y
```

## Description

Logical AND (`&&`) evaluates operands from left to right, returning immediately with the value of the first [falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) operand it encounters; if all values are [truthy](https://developer.mozilla.org/en-US/docs/Glossary/truthy), the value of the last operand is returned.

If a value can be converted to `true`, the value is so-called [truthy](https://developer.mozilla.org/en-US/docs/Glossary/truthy). If a value can be converted to `false`, the value is so-called [falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md).

Examples of expressions that can be converted to false are:

- `false`;
- `null`;
- `NaN`;
- `0`;
- empty string (`""` or `''` or ` `` `);
- `undefined`.

The AND operator preserves non-Boolean values and returns them as they are:

```js
result = "" && "foo"; // result is assigned "" (empty string)
result = 2 && 0; // result is assigned 0
result = "foo" && 4; // result is assigned 4
```

Even though the `&&` operator can be used with non-Boolean operands, it is still considered a boolean operator since its return value can always be
converted to a [boolean primitive](Web-JavaScript-Guide-Data_structures--9be14f31a3.md).
To explicitly convert its return value (or any expression in general) to the corresponding boolean value, use a double [NOT operator](Web-JavaScript-Reference-Operators-Logical_NOT--85464ab4c7.md) or the [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean-Boolean--0b0a589725.md) constructor.

### Short-circuit evaluation

The logical AND expression is a short-circuit operator.
As each operand is converted to a boolean, if the result of one conversion is found to be `false`, the AND operator stops and returns the original value of that falsy operand; it does **not** evaluate any of the remaining operands.

Consider the pseudocode below.

```plain
(some falsy expression) && expr
```

The `expr` part is **never evaluated** because the first operand `(some falsy expression)` is evaluated as [falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md).
If `expr` is a function, the function is never called.
See the example below:

```js
function A() {
  console.log("called A");
  return false;
}
function B() {
  console.log("called B");
  return true;
}

console.log(A() && B());
// Logs "called A" to the console due to the call for function A,
// && evaluates to false (function A returns false), then false is logged to the console;
// the AND operator short-circuits here and ignores function B
```

### Operator precedence

The AND operator has a higher precedence than the OR operator, meaning the `&&` operator is executed before the `||` operator (see [operator precedence](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md)).

```js-nolint
true || false && false; // true
true && (false || false); // false
(2 === 3) || (4 < 0) && (1 === 1); // false
```

## Examples

### Using AND

The following code shows examples of the `&&` (logical AND)
operator.

```js
a1 = true && true; // t && t returns true
a2 = true && false; // t && f returns false
a3 = false && true; // f && t returns false
a4 = false && 3 === 4; // f && f returns false
a5 = "Cat" && "Dog"; // t && t returns "Dog"
a6 = false && "Cat"; // f && t returns false
a7 = "Cat" && false; // t && f returns false
a8 = "" && false; // f && f returns ""
a9 = false && ""; // f && f returns false
```

### Conversion rules for booleans

#### Converting AND to OR

The following operation involving **booleans**:

```js-nolint
bCondition1 && bCondition2
```

is always equal to:

```js-nolint
!(!bCondition1 || !bCondition2)
```

#### Converting OR to AND

The following operation involving **booleans**:

```js-nolint
bCondition1 || bCondition2
```

is always equal to:

```js-nolint
!(!bCondition1 && !bCondition2)
```

### Removing nested parentheses

As logical expressions are evaluated left to right, it is always possible to remove parentheses from a complex expression provided that certain rules are followed.

The following composite operation involving **booleans**:

```js-nolint
bCondition1 || (bCondition2 && bCondition3)
```

is always equal to:

```js-nolint
bCondition1 || bCondition2 && bCondition3
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_AND)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_AND)

## See also

- [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md)
- [Truthy](https://developer.mozilla.org/en-US/docs/Glossary/Truthy)
- [Falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md)
