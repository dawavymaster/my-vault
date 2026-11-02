---
title: MDN — Grouping operator ( )
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Grouping
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dd3cbf6eff6eb518cd0c9919e2c44a8daab2dbc99c290e3ca58fba94c9f4c759
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 671
---

# MDN — Grouping operator ( )

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IIFE](../glossary/Glossary-IIFE--6942520cf1.md) · [Arrow function expressions](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md) · [Lexical grammar](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) · [Expressions and operators](Web-JavaScript-Reference-Operators--acb6be4d83.md) · [Comma operator (,)](Web-JavaScript-Reference-Operators-Comma_operator--292c2a3446.md) · [Operator precedence](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Grouping) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/grouping/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/grouping/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.grouping`

## Reference text

The **grouping `( )`** operator controls the precedence of evaluation in expressions. It also acts as a container for arbitrary expressions in certain syntactic constructs, where ambiguity or syntax errors would otherwise occur.

[MDN InteractiveExample — JavaScript Demo: Grouping operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Grouping)

```js-nolint interactive-example
console.log(1 + 2 * 3); // 1 + 6
// Expected output: 7

console.log(1 + (2 * 3)); // 1 + 6
// Expected output: 7

console.log((1 + 2) * 3); // 3 * 3
// Expected output: 9

console.log(1 * 3 + 2 * 3); // 3 + 6
// Expected output: 9
```

## Syntax

```js-nolint
(expression)
```

### Parameters

- `expression`
  - : Any [expression](Web-JavaScript-Reference-Operators--acb6be4d83.md) to be evaluated, including [comma-joined](Web-JavaScript-Reference-Operators-Comma_operator--292c2a3446.md) expressions.

## Description

The grouping operator consists of a pair of parentheses around an expression that groups the contents. The operator overrides the normal [operator precedence](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md), so that operators with lower precedence (as low as the [comma](Web-JavaScript-Reference-Operators-Comma_operator--292c2a3446.md) operator) can be evaluated before an operator with higher precedence.

## Examples

### Using the grouping operator

Evaluating addition and subtraction before multiplication and division.

```js-nolint
const a = 1;
const b = 2;
const c = 3;

// default precedence
a + b * c; // 7
// evaluated by default like this
a + (b * c); // 7

// now overriding precedence
// addition before multiplication
(a + b) * c; // 9

// which is equivalent to
a * c + b * c; // 9
```

Notice in these examples that the order in which the _operators_ evaluate has changed, but the order in which the _operands_ evaluate has not. For example, in this code, the function invocations `a()`, `b()`, and `c()` are evaluated left-to-right (the normal order of evaluation) before the operator order is considered.

```js
a() * (b() + c());
```

The function `a` will be called before the function `b`, which will be called before the function `c`. For more on operator precedence, see its [reference page](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md).

### Using the grouping operator to eliminate parsing ambiguity

An [expression statement](Web-JavaScript-Reference-Statements-Expression_statement--773d89b8d2.md) cannot start with the keyword `function`, because the parser would see it as the start of a [function declaration](Web-JavaScript-Reference-Statements-function--10e92f578e.md). This means the following [IIFE](../glossary/Glossary-IIFE--6942520cf1.md) syntax is invalid:

```js-nolint example-bad
function () {
  // code
}();
```

The grouping operator can be used to eliminate this ambiguity, since when the parser sees the left parenthesis, it knows that what follows must be an expression instead of a declaration.

```js
(function () {
  // code
})();
```

You may also use the [`void`](Web-JavaScript-Reference-Operators-void--ce5ef28def.md) operator to eliminate ambiguity.

In an [arrow function](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md) expression body (one that directly returns an expression without the keyword `return`), the grouping operator can be used to return an object literal expression, because otherwise the left curly brace would be interpreted as the start of the function body.

```js
const f = () => ({ a: 1 });
```

If a property is accessed on a number literal, the [property accessor](Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md) dot `.` may be ambiguous with a decimal point, unless the number already has a decimal point. You can wrap integer literals in parentheses to eliminate this ambiguity.

```js
(1).toString(); // "1"
```

<!-- TODO in the future we can add a decorator section -->

### Grouping operator and automatic semicolon insertion

The grouping operator can mitigate [automatic semicolon insertion](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) (ASI) pitfalls. For example, the `return` keyword and the returned expression cannot have a line break in between:

```js-nolint example-bad
function sum(a, b) {
  return
    a + b;
}
```

This code will return `undefined`, because a semicolon is inserted directly after the `return` keyword, which causes the function to return immediately without evaluating `a + b`. In case the returned expression is long and you want to keep it well-formatted, you may use the grouping operator to signify that the `return` keyword is followed by an expression and prevent semicolon insertion:

```js-nolint example-good
function sum(a, b) {
  return (
    a + b
  );
}
```

However, grouping may also _introduce_ ASI hazards. When a line starts with a left parenthesis and the previous line ends with an expression, the parser will not insert a semicolon before the line break, because it could be the middle of a function call. For example:

```js-nolint example-bad
const a = 1
(1).toString()
```

This code would be parsed as:

```js
const a = 1(1).toString();
```

Which throws "TypeError: 1 is not a function". If your coding style does not use semicolons, remember that when a line starts with a left parenthesis, _prefix_ it with a semicolon. This practice is recommended by several formatters and/or style guides, including [Prettier](https://prettier.io/docs/rationale.html#semicolons) and [standard](https://standardjs.com/rules.html#semicolons).

```js-nolint example-good
const a = 1
;(1).toString()
```

For more advice on working with ASI, see its [reference section](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Grouping)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Grouping)

## See also

- [Operator precedence](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md)
- [delete](Web-JavaScript-Reference-Operators-delete--952c51b794.md)
- [typeof](Web-JavaScript-Reference-Operators-typeof--dabd3fbb52.md)
