---
title: MDN — Logical OR (||)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_OR
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8f25f8b44f9586a8fc029bdece3b97176a7bc929e2a114c6cf0a05c177fc5840
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 464
---

# MDN — Logical OR (||)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) · [Boolean() constructor](Web-JavaScript-Reference-Global_Objects-Boolean-Boolean--0b0a589725.md) · [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) · [Logical NOT (!)](Web-JavaScript-Reference-Operators-Logical_NOT--85464ab4c7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_OR) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/logical_or/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/logical_or/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.logical_or`

## Reference text

The **logical OR (`||`)** (logical disjunction) operator for a set of operands
is true if and only if one or more of its operands is true. It is typically used with
boolean (logical) values. When it is, it returns a Boolean value. However,
the `||` operator actually returns the value of one of the specified
operands, so if this operator is used with non-Boolean values, it will return a
non-Boolean value.

[MDN InteractiveExample — JavaScript Demo: Logical OR (||) operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_OR)

```js interactive-example
const a = 3;
const b = -2;

console.log(a > 0 || b > 0);
// Expected output: true
```

## Syntax

```js-nolint
x || y
```

## Description

If `x` can be converted to `true`, returns
`x`; else, returns `y`.

If a value can be converted to `true`, the value is so-called
[truthy](https://developer.mozilla.org/en-US/docs/Glossary/truthy). If a value can be converted to `false`, the value is
so-called [falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md).

Examples of expressions that can be converted to false are:

- `null`;
- `NaN`;
- `0`;
- empty string (`""` or `''` or ` `` `);
- `undefined`.

Even though the `||` operator can be used with operands that are not Boolean
values, it can still be considered a boolean operator since its return value can always
be converted to a [boolean primitive](Web-JavaScript-Guide-Data_structures--9be14f31a3.md).
To explicitly convert its return value (or any expression in general) to the
corresponding boolean value, use a double [NOT operator](Web-JavaScript-Reference-Operators-Logical_NOT--85464ab4c7.md) or the [Boolean()](Web-JavaScript-Reference-Global_Objects-Boolean-Boolean--0b0a589725.md)
constructor.

### Short-circuit evaluation

The logical OR expression is evaluated left to right, it is tested for possible
"short-circuit" evaluation using the following rule:

`(some truthy expression) || expr` is short-circuit evaluated to
the truthy expression.

Short circuit means that the `expr` part above is **not
evaluated**, hence any side effects of doing so do not take effect (e.g., if
`expr` is a function call, the calling never takes place). This
happens because the value of the operator is already determined after the evaluation of
the first operand. See example:

```js
function A() {
  console.log("called A");
  return false;
}
function B() {
  console.log("called B");
  return true;
}

console.log(B() || A());
// Logs "called B" due to the function call,
// then logs true (which is the resulting value of the operator)
```

### Operator precedence

The following expressions might seem equivalent, but they are not, because the
`&&` operator is executed before the `||` operator
(see [operator precedence](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md)).

```js-nolint
true || false && false; // returns true, because && is executed first
(true || false) && false; // returns false, because grouping has the highest precedence
```

## Examples

### Using OR

The following code shows examples of the `||` (logical OR) operator.

```js
true || true; // t || t returns true
false || true; // f || t returns true
true || false; // t || f returns true
false || 3 === 4; // f || f returns false
"Cat" || "Dog"; // t || t returns "Cat"
false || "Cat"; // f || t returns "Cat"
"Cat" || false; // t || f returns "Cat"
"" || false; // f || f returns false
false || ""; // f || f returns ""
false || varObject; // f || object returns varObject
```

> [!NOTE]
> If you use this operator to provide a default value to some
> variable, be aware that any _falsy_ value will not be used. If you only need to
> filter out [`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md) or [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md), consider using
> [the nullish coalescing operator](Web-JavaScript-Reference-Operators-Nullish_coalescing--471f7965c2.md).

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

As logical expressions are evaluated left to right, it is always possible to remove
parentheses from a complex expression following some rules.

The following composite operation involving **booleans**:

```js-nolint
bCondition1 && (bCondition2 || bCondition3)
```

is always equal to:

```js-nolint
!(!bCondition1 || !bCondition2 && !bCondition3)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_OR)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_OR)

## See also

- [Nullish coalescing operator (`??`)](Web-JavaScript-Reference-Operators-Nullish_coalescing--471f7965c2.md)
- [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md)
- [Truthy](https://developer.mozilla.org/en-US/docs/Glossary/Truthy)
- [Falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md)
