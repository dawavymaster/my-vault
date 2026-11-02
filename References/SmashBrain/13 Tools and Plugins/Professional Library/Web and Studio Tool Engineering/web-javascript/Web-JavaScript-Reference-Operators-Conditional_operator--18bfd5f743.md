---
title: MDN — Conditional (ternary) operator
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Conditional_operator
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1c9172fa315787ccd7a23bc837d378e6471c3bc9120cf2b032880d47dc6869de
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 283
---

# MDN — Conditional (ternary) operator

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) · [Making decisions in your code — conditionals](../learn_web_development/Learn_web_development-Core-Scripting-Conditionals--963e17ec74.md) · [Expressions and operators](Web-JavaScript-Guide-Expressions_and_operators--3483ecfcf1.md) · [Nullish coalescing operator (??)](Web-JavaScript-Reference-Operators-Nullish_coalescing--471f7965c2.md) · [Optional chaining (?.)](Web-JavaScript-Reference-Operators-Optional_chaining--a9fde0c70f.md) · [if...else](Web-JavaScript-Reference-Statements-if-else--25ca7feb35.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Conditional_operator) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/conditional_operator/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/conditional_operator/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.conditional`

## Reference text

The **conditional (ternary) operator** is the only JavaScript operator that takes three operands:
a condition followed by a question mark (`?`), then an expression to execute if the condition is [truthy](https://developer.mozilla.org/en-US/docs/Glossary/truthy) followed by a colon (`:`), and finally the expression to execute if the condition is [falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md).
This operator is frequently used as an alternative to an [`if...else`](Web-JavaScript-Reference-Statements-if-else--25ca7feb35.md) statement.

[MDN InteractiveExample — JavaScript Demo: Conditional operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Conditional_operator)

```js interactive-example
function getFee(isMember) {
  return isMember ? "$2.00" : "$10.00";
}

console.log(getFee(true));
// Expected output: "$2.00"

console.log(getFee(false));
// Expected output: "$10.00"

console.log(getFee(null));
// Expected output: "$10.00"
```

## Syntax

```js-nolint
condition ? exprIfTrue : exprIfFalse
```

### Parameters

- `condition`
  - : An expression whose value is used as a condition.
- `exprIfTrue`
  - : An expression which is executed if the `condition` evaluates to a [truthy](https://developer.mozilla.org/en-US/docs/Glossary/truthy) value (one which equals or can be converted to `true`).
- `exprIfFalse`
  - : An expression which is executed if the `condition` is [falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) (that is, has a value which can be converted to `false`).

## Description

Besides `false`, possible falsy expressions are: `null`, `NaN`, `0`, the empty string (`""`), and `undefined`.
If `condition` is any of these, the result of the conditional expression will be the result of executing the expression `exprIfFalse`.

## Examples

### A basic example

```js
const age = 26;
const beverage = age >= 21 ? "Beer" : "Juice";
console.log(beverage); // "Beer"
```

### Handling null values

One common usage is to handle a value that may be `null`:

```js
const greeting = (person) => {
  const name = person ? person.name : "stranger";
  return `Howdy, ${name}`;
};

console.log(greeting({ name: "Alice" })); // "Howdy, Alice"
console.log(greeting(null)); // "Howdy, stranger"
```

### Conditional chains

The ternary operator is right-associative, which means it can be "chained" in the following way, similar to an `if … else if … else if … else` chain:

```js-nolint
function example() {
  return condition1 ? value1
    : condition2 ? value2
    : condition3 ? value3
    : value4;
}
```

This is equivalent to the following [`if...else`](Web-JavaScript-Reference-Statements-if-else--25ca7feb35.md) chain.

```js
function example() {
  if (condition1) {
    return value1;
  } else if (condition2) {
    return value2;
  } else if (condition3) {
    return value3;
  } else {
    return value4;
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Conditional_operator)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Conditional_operator)

## See also

- [`if...else`](Web-JavaScript-Reference-Statements-if-else--25ca7feb35.md)
- [Nullish coalescing operator (`??`)](Web-JavaScript-Reference-Operators-Nullish_coalescing--471f7965c2.md)
- [Optional chaining (`?.`)](Web-JavaScript-Reference-Operators-Optional_chaining--a9fde0c70f.md)
- [Learn: Making decisions in your code — conditionals](../learn_web_development/Learn_web_development-Core-Scripting-Conditionals--963e17ec74.md)
- [Expressions and operators](Web-JavaScript-Guide-Expressions_and_operators--3483ecfcf1.md) guide
