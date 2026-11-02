---
title: MDN — Comma operator (,)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Comma_operator
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cb543f1c31efd64ef6b8f5063bf1167d29ec5560cc3a3e76e0487333548db8bd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 861
---

# MDN — Comma operator (,)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IIFE](../glossary/Glossary-IIFE--6942520cf1.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Arrow function expressions](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md) · [get](Web-JavaScript-Reference-Functions-get--4c68d5cec0.md) · [Array.prototype.map()](Web-JavaScript-Reference-Global_Objects-Array-map--d9f1206266.md) · [Array.prototype.reduce()](Web-JavaScript-Reference-Global_Objects-Array-reduce--dffd972f99.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Comma_operator) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/comma_operator/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/comma_operator/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.comma`

## Reference text

The **comma (`,`)** operator evaluates each of its operands (from left to right) and returns the value of the last operand. This is commonly used to provide multiple updaters to a [`for`](Web-JavaScript-Reference-Statements-for--16c4536db3.md) loop's afterthought.

[MDN InteractiveExample — JavaScript Demo: Comma (,) operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Comma_operator)

```js interactive-example
let x = 1;

x = (x++, x);

console.log(x);
// Expected output: 2

x = (2, 3);

console.log(x);
// Expected output: 3
```

## Syntax

```js-nolint
expr1, expr2, expr3/* , … */
```

### Parameters

- `expr1`, `expr2`, `expr3`, …
  - : One or more expressions, the last of which is returned as the value of the compound expression.

## Description

You can use the comma operator when you want to include multiple expressions in a location that requires a single expression. The most common usage of this operator is to supply multiple updaters in a `for` loop. For an idiom allowing multiple _statements_ in a location that requires a single expression, you may use an [IIFE](../glossary/Glossary-IIFE--6942520cf1.md).

Because all expressions except the last are evaluated and then discarded, these expressions must have side effects to be useful. Common expressions that have side effects are assignments, function calls, and [`++`](Web-JavaScript-Reference-Operators-Increment--902164f0b4.md) and [`--`](Web-JavaScript-Reference-Operators-Decrement--3feb1687c4.md) operators. Others may also have side effects if they invoke [getters](Web-JavaScript-Reference-Functions-get--4c68d5cec0.md) or trigger [type coercions](Web-JavaScript-Guide-Data_structures--9be14f31a3.md).

The comma operator has the lowest [precedence](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md) of all operators. If you want to incorporate a comma-joined expression into a bigger expression, you must parenthesize it.

The comma operator is completely different from commas used as syntactic separators in other locations, which include:

- Elements in array initializers (`[1, 2, 3]`)
- Properties in [object initializers](Web-JavaScript-Reference-Operators-Object_initializer--64604bd359.md) (`{ a: 1, b: 2 }`)
- Parameters in [function declarations](Web-JavaScript-Reference-Statements-function--10e92f578e.md)/expressions (`function f(a, b) { … }`)
- Arguments in function calls (`f(1, 2)`)
- [Binding](https://developer.mozilla.org/en-US/docs/Glossary/Binding) lists in [`let`](Web-JavaScript-Reference-Statements-let--3f91581b25.md), [`const`](Web-JavaScript-Reference-Statements-const--96a2e8d097.md), or [`var`](Web-JavaScript-Reference-Statements-var--473f77edc4.md) declarations (`const a = 1, b = 2;`)
- Import lists in [`import`](Web-JavaScript-Reference-Statements-import--c86a159b3c.md) declarations (`import { a, b } from "c";`)
- Export lists in [`export`](Web-JavaScript-Reference-Statements-export--73a3c36598.md) declarations (`export { a, b };`)

In fact, although some of these places accept almost all expressions, they don't accept comma-joined expressions because that would be ambiguous with the syntactic comma separators. In this case, you must parenthesize the comma-joined expression. For example, the following is a `const` declaration that declares two variables, where the comma is not the comma operator:

```js-nolint
const a = 1, b = 2;
```

It is different from the following, where `b = 2` is an [assignment expression](Web-JavaScript-Reference-Operators-Assignment--49d39c3ff1.md), not a declaration. The value of `a` is `2`, the return value of the assignment, while the value of `1` is discarded:

```js-nolint
const a = (1, b = 2);
```

Comma operators cannot appear as [trailing commas](Web-JavaScript-Reference-Trailing_commas--55b1771ba7.md).

## Examples

### Using the comma operator in a for loop

If `a` is a 2-dimensional array with 10 elements on each side, the following code uses the comma operator to increment `i` and decrement `j` at once, thus printing the values of the diagonal elements in the array:

```js
const a = Array.from({ length: 10 }, () =>
  Array.from({ length: 10 }, Math.random),
); // A 10×10 array of random numbers

for (let i = 0, j = 9; i <= 9; i++, j--) {
  console.log(`a[${i}][${j}] = ${a[i][j]}`);
}
```

### Using the comma operator to join assignments

Because commas have the lowest [precedence](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md) — even lower than assignment — commas can be used to join multiple assignment expressions. In the following example, `a` is set to the value of `b = 3` (which is 3). Then, the `c = 4` expression evaluates and its result becomes the return value of the entire comma expression.

```js-nolint
let a, b, c;

a = b = 3, c = 4; // Returns 4
console.log(a); // 3 (left-most)

let x, y, z;

x = (y = 5, z = 6); // Returns 6
console.log(x); // 6 (right-most)
```

### Processing and then returning

Another example that one could make with the comma operator is processing before returning. As stated, only the last element will be returned but all others are going to be evaluated as well. So, one could do:

```js-nolint
function myFunc() {
  let x = 0;

  return (x += 1, x); // the same as return ++x;
}
```

This is especially useful for one-line [arrow functions](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md). The following example uses a single [`map()`](Web-JavaScript-Reference-Global_Objects-Array-map--d9f1206266.md) to get both the sum of an array and the squares of its elements, which would otherwise require two iterations, one with [`reduce()`](Web-JavaScript-Reference-Global_Objects-Array-reduce--dffd972f99.md) and one with `map()`:

```js
let sum = 0;
const squares = [1, 2, 3, 4, 5].map((x) => ((sum += x), x * x));
console.log(squares); // [1, 4, 9, 16, 25]
console.log(sum); // 15
```

### Discarding reference binding

The comma operator always returns the last expression as a _value_ instead of a _reference_. This causes some contextual information such as the [`this`](Web-JavaScript-Reference-Operators-this--623ce96d45.md) binding to be lost. For example, a property access returns a reference to the function, which also remembers the object that it's accessed on, so that calling the property works properly. If the method is returned from a comma expression, then the function is called as if it's a new function value, and `this` is `undefined`.

```js-nolint
const obj = {
  value: "obj",
  method() {
    console.log(this.value);
  },
};

obj.method(); // "obj"
(obj.method)(); // "obj" (the grouping operator still returns the reference)
(0, obj.method)(); // undefined (the comma operator returns a new value)
```

You can enter [indirect eval](Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md) with this technique, because direct eval requires the function call to happen on the reference to the `eval()` function.

```js-nolint
globalThis.isDirectEval = false;

{
  const isDirectEval = true;
  console.log(eval("isDirectEval")); // true
  console.log((eval)("isDirectEval")); // true (the grouping operator still returns a reference to `eval`)
  console.log((0, eval)("isDirectEval")); // false (the comma operator returns a new value)
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Comma_operator)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Comma_operator)

## See also

- [`for`](Web-JavaScript-Reference-Statements-for--16c4536db3.md)
- [IIFE](../glossary/Glossary-IIFE--6942520cf1.md)
