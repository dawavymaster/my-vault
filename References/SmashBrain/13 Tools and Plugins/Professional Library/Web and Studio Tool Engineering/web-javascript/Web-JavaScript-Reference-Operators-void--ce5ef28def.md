---
title: MDN — void operator
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/void
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4629cac8c7b0af2655ea1614e00b9a89115ff2040d7bd2c0496dff59f52431f9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 584
---

# MDN — void operator

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IIFE](../glossary/Glossary-IIFE--6942520cf1.md) · [Expressions and operators](Web-JavaScript-Guide-Expressions_and_operators--3483ecfcf1.md) · [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) · [Operator precedence](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md) · [function expression](Web-JavaScript-Reference-Operators-function--a458c48745.md) · [Expression statement](Web-JavaScript-Reference-Statements-Expression_statement--773d89b8d2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/void) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/void/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/void/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.void`

## Reference text

The **`void`** operator evaluates the given
`expression` and then returns [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

[MDN InteractiveExample — JavaScript Demo: void operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/void)

```js interactive-example
const output = void 1;
console.log(output);
// Expected output: undefined

void console.log("expression evaluated");
// Expected output: "expression evaluated"

void (function iife() {
  console.log("iife is executed");
})();
// Expected output: "iife is executed"

void function test() {
  console.log("test function executed");
};
try {
  test();
} catch (e) {
  console.log("test function is not defined");
  // Expected output: "test function is not defined"
}
```

## Syntax

```js-nolint
void expression
```

## Description

This operator allows evaluating expressions that produce a value into places where an
expression that evaluates to [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) is desired.

The `void` operator is often used merely to obtain the
`undefined` primitive value, usually using `void(0)` (which is
equivalent to `void 0`). In these cases, the global variable
[undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) can be used.

It should be noted that [the precedence](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md)
of the `void` operator should be taken into account and that
parentheses can help clarify the resolution of the expression following the
`void` operator:

```js
void 2 === "2"; // (void 2) === '2', returns false
void (2 === "2"); // void (2 === '2'), returns undefined
```

## Examples

### Immediately Invoked Function Expressions

When using an [immediately-invoked function expression](../glossary/Glossary-IIFE--6942520cf1.md), the `function` keyword cannot be at the immediate start of the [statement](Web-JavaScript-Reference-Statements-Expression_statement--773d89b8d2.md), because that would be parsed as a [function declaration](Web-JavaScript-Reference-Statements-function--10e92f578e.md), and would generate a syntax error when the parentheses representing invocation is reached — if the function is unnamed, it would immediately be a syntax error if the function is parsed as a declaration.

```js-nolint example-bad
function iife() {
  console.log("Executed!");
}(); // SyntaxError: Unexpected token ')'

function () {
  console.log("Executed!");
}(); // SyntaxError: Function statements require a function name
```

In order for the function to be parsed as an [expression](Web-JavaScript-Reference-Operators-function--a458c48745.md), the `function` keyword has to appear at a position that only accepts expressions, not statements. This can be achieved by prefixing the keyword with a [unary operator](Web-JavaScript-Guide-Expressions_and_operators--3483ecfcf1.md), which only accepts expressions as operands. Function invocation has higher [precedence](Web-JavaScript-Reference-Operators-Operator_precedence--2a0719a1d1.md) than unary operators, so it will be executed first. Its return value (which is almost always `undefined`) will be passed to the unary operator and then immediately discarded.

Of all the unary operators, `void` offers the best semantic, because it clearly signals that the return value of the function invocation should be discarded.

```js-nolint
void function () {
  console.log("Executed!");
}();

// Logs "Executed!"
```

This is a bit longer than wrapping the function expression in parentheses, which has the same effect of forcing the `function` keyword to be parsed as the start of an expression instead of a statement.

```js
(function () {
  console.log("Executed!");
})();
```

Note that this trick only applies to IIFEs defined with the `function` keyword. Attempting to use the `void` operator to avoid parentheses for an arrow function results in a syntax error. Arrow function expressions always require parentheses around them when being called.

```js example-bad
void () => { console.log("iife!"); }(); // SyntaxError: Malformed arrow function parameter list
```

### JavaScript URIs

When a browser follows a [`javascript:` URI](../web-uri/Web-URI-Reference-Schemes-javascript--32a967a624.md), it evaluates the code in the URI
and then replaces the contents of the page with the returned value, unless the returned
value is [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md). The `void` operator can be used to return
`undefined`. For example:

```html
<a href="javascript:void(0);">Click here to do nothing</a>

<a href="javascript:void(document.body.style.backgroundColor='green');">
  Click here for green background
</a>
```

> [!NOTE]
> `javascript:` pseudo protocol is discouraged over
> other alternatives, such as unobtrusive event handlers.

### Non-leaking Arrow Functions

Arrow functions introduce a short-hand braceless syntax that returns an expression.
This can cause unintended side effects if the expression is a function call where the returned value changes from `undefined` to some other value.

For example, if `doSomething()` returns `false` in the code below, the checkbox will no longer be marked as checked or unchecked when the checkbox is clicked (returning `false` from the handler disables the default action).

```js example-bad
checkbox.onclick = () => doSomething();
```

This is unlikely to be desired behavior!
To be safe, when the return value of a function is not intended to be used, it can be passed to the `void` operator to ensure that (for example) changing APIs do not cause arrow functions' behaviors to change.

```js example-good
checkbox.onclick = () => void doSomething();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/void)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/void)

## See also

- [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)
