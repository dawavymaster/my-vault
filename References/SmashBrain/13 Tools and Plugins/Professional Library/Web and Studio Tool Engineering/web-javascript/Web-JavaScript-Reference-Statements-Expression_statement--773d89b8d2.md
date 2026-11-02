---
title: MDN — Expression statement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/Expression_statement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0fa815c57ad6aecc18671a590198474f20952ca9da1766b1c951fcdbc772806c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 707
---

# MDN — Expression statement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [get](Web-JavaScript-Reference-Functions-get--4c68d5cec0.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Lexical grammar](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) · [Expressions and operators](Web-JavaScript-Reference-Operators--acb6be4d83.md) · [Conditional (ternary) operator](Web-JavaScript-Reference-Operators-Conditional_operator--18bfd5f743.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/Expression_statement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/expression_statement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/expression_statement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-statement`
- spec-urls: `https://tc39.es/ecma262/multipage/ecmascript-language-statements-and-declarations.html#sec-expression-statement`

## Reference text

An **expression statement** is an expression used in a place where a statement is expected. The expression is evaluated and its result is discarded — therefore, it makes sense only for expressions that have side effects, such as executing a function or updating a variable.

## Syntax

```js-nolint
expression;
```

- `expression`
  - : An arbitrary [expression](Web-JavaScript-Reference-Operators--acb6be4d83.md) to be evaluated. There are [certain expressions](#forbidden_expressions) that may be ambiguous with other statements and are thus forbidden.

## Description

Apart from the [dedicated statement syntaxes](Web-JavaScript-Reference-Statements--1d62880966.md), you can also use almost any [expression](Web-JavaScript-Reference-Operators--acb6be4d83.md) as a statement on its own. The expression statement syntax requires a semicolon at the end, but the [automatic semicolon insertion](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) process may insert one for you if the lack of a semicolon results in invalid syntax.

Because the expression is evaluated and then discarded, the result of the expression is not available. Therefore, the expression must have some side effect for it to be useful. Expression statements are commonly:

- Function calls (`console.log("Hello");`, `[1, 2, 3].forEach((i) => console.log(i));`)
- [Tagged template literals](Web-JavaScript-Reference-Template_literals--6996f824dc.md)
- [Assignment expressions](Web-JavaScript-Reference-Operators--acb6be4d83.md), including compound assignments
- [Increment and decrement operators](Web-JavaScript-Reference-Operators--acb6be4d83.md)
- [`delete`](Web-JavaScript-Reference-Operators-delete--952c51b794.md)
- [`import()`](Web-JavaScript-Reference-Operators-import--300ba3cd57.md)
- [`yield`](Web-JavaScript-Reference-Operators-yield--a7531ad823.md) and [`yield*`](Web-JavaScript-Reference-Operators-yield--a42d9e9e4c.md)

Others may also have side effects if they invoke [getters](Web-JavaScript-Reference-Functions-get--4c68d5cec0.md) or trigger [type coercions](Web-JavaScript-Guide-Data_structures--9be14f31a3.md).

### Forbidden expressions

In order for an expression to be used as a statement, it must not be ambiguous with other statement syntaxes. Therefore, the expression must not start with any of the following tokens:

- `function`: which would be a [`function` declaration](Web-JavaScript-Reference-Statements-function--10e92f578e.md) or [`function*` declaration](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md), not a [`function` expression](Web-JavaScript-Reference-Operators-function--a458c48745.md) or [`function*` expression](Web-JavaScript-Reference-Operators-function--aad340ad72.md)
- `async function`: which would be an [`async function` declaration](Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md) or [`async function*` declaration](Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md), not an [`async function` expression](Web-JavaScript-Reference-Operators-async_function--2250bead35.md) or [`async function*` expression](Web-JavaScript-Reference-Operators-async_function--5839c1d96b.md)
- `class`: which would be a [`class` declaration](Web-JavaScript-Reference-Statements-class--d25325ef06.md), not a [`class` expression](Web-JavaScript-Reference-Operators-class--61131ef869.md)
- `let[`: which would be a [`let` declaration](Web-JavaScript-Reference-Statements-let--3f91581b25.md) with [array destructuring](Web-JavaScript-Reference-Operators-Destructuring--17422c88e7.md), not a [property accessor](Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md) on a variable called `let` (`let` can only be an identifier in [non-strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md))
- `{`: which would be a [block statement](Web-JavaScript-Reference-Statements-block--f69bd40e47.md), not an [object literal](Web-JavaScript-Reference-Operators-Object_initializer--64604bd359.md)

Therefore, all of the following are invalid:

```js-nolint example-bad
function foo() {
  console.log("foo");
}(); // SyntaxError: Unexpected token '('

// For some reason, you have a variable called `let`
var let = [1, 2, 3];
let[0] = 4; // SyntaxError: Invalid destructuring assignment target

{
  foo: 1,
  bar: 2, // SyntaxError: Unexpected token ':'
};
```

More dangerously, sometimes the code happens to be valid syntax, but is not what you intend.

```js-nolint example-bad
// For some reason, you have a variable called `let`
var let = [1, 2, 3];

function setIndex(index, value) {
  if (index >= 0) {
    // Intend to assign to the array `let`, but instead creates an extra variable!
    let[index] = value;
  }
}

setIndex(0, [1, 2]);
console.log(let); // [1, 2, 3]

// This is not an object literal, but a block statement,
// where `foo` is a label and `1` is an expression statement.
// This often happens in the console
{ foo: 1 };
```

To avoid these problems, you can use parentheses, so that the statement is unambiguously an expression statement.

```js example-good
(function foo() {
  console.log("foo");
})();
```

## Examples

### Avoiding control flow statements

You can avoid almost all use of control flow statements using expression statements. For example, `if...else` can be replaced with [ternary operators](Web-JavaScript-Reference-Operators-Conditional_operator--18bfd5f743.md) and [logical operators](Web-JavaScript-Reference-Operators--acb6be4d83.md). Iterative statements like `for` or `for...of` can be replaced with [array methods](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md).

```js
// Using control flow statements
function range(start, end) {
  if (start > end) {
    [start, end] = [end, start];
  }
  const result = [];
  for (let i = start; i < end; i++) {
    result.push(i);
  }
  return result;
}

// Using expression statements
function range2(start, end) {
  start > end && ([start, end] = [end, start]);
  return Array.from({ length: end - start }, (_, i) => start + i);
}
```

> [!WARNING]
> This only demonstrates a capability of the language. Excessive use of expression statements as a substitute for control-flow statements can make code much less readable.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/Expression_statement)

## See also

- [Statements and declarations](Web-JavaScript-Reference-Statements--1d62880966.md)
- [Expressions and operators](Web-JavaScript-Reference-Operators--acb6be4d83.md)
