---
title: MDN — Function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Function
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0b0150540b3852ffc1d8b635070e81942b4a9fe89d1b1cca4725005709c0d6eb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 282
---

# MDN — Function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IIFE](Glossary-IIFE--6942520cf1.md) · [JavaScript](Glossary-JavaScript--f7bd363848.md) · [Object](Glossary-Object--3d53027861.md) · [Scope](Glossary-Scope--b99b598c9c.md) · [Functions](../web-javascript/Web-JavaScript-Guide-Functions--4bf49778b1.md) · [Arrow function expressions](../web-javascript/Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Function) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/function/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/function/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **function** is a code snippet that can be called by other code or by itself, or a [variable](https://developer.mozilla.org/en-US/docs/Glossary/variable) that refers to the function. When a function is called, [arguments](https://developer.mozilla.org/en-US/docs/Glossary/Argument) are passed to the function as input, and the function can optionally return a value. A function in [JavaScript](Glossary-JavaScript--f7bd363848.md) is also an [object](Glossary-Object--3d53027861.md).

A function name is an [identifier](https://developer.mozilla.org/en-US/docs/Glossary/identifier) included as part of a function declaration or function expression. The function name's [scope](Glossary-Scope--b99b598c9c.md) depends on whether the function name is a declaration or expression.

## Different types of functions

An **anonymous function** is a function without a function name. Only function expressions can be anonymous, function declarations must have a name:

```js
// Anonymous function created as a function expression
(function () {});

// Anonymous function created as an arrow function
() => {};
```

The following terms are not used in the ECMAScript language specification, they're jargon used to refer to different types of functions.

A **named function** is a function with a function name:

```js
// Function declaration
function foo() {}

// Named function expression
(function bar() {});

// Arrow function
const baz = () => {};
```

An **inner function** is a function inside another function (`square` in this case). An **outer function** is a function containing a function (`addSquares` in this case):

```js
function addSquares(a, b) {
  function square(x) {
    return x * x;
  }
  return square(a) + square(b);
}

// Arrow function
const addSquares2 = (a, b) => {
  const square = (x) => x * x;
  return square(a) + square(b);
};
```

A **recursive function** is a function that calls itself. See [recursion](https://developer.mozilla.org/en-US/docs/Glossary/Recursion).

```js
function loop(x) {
  if (x >= 10) return;
  loop(x + 1);
}

// Arrow function
const loop2 = (x) => {
  if (x >= 10) return;
  loop2(x + 1);
};
```

An **Immediately Invoked Function Expression** ([IIFE](Glossary-IIFE--6942520cf1.md)) is a function that is called directly after the function is loaded into the browser's compiler. The way to identify an IIFE is by locating the extra left and right parenthesis at the end of the function's definition.

Function expressions, named or anonymous, can be called immediately.

```js
(function foo() {
  console.log("Hello Foo");
})();

(function food() {
  console.log("Hello Food");
})();

(() => console.log("hello world"))();
```

Declared functions can't be called immediately this way, because IIFEs must be function _expressions_.

```js-nolint example-bad
function foo() {
  console.log("Hello Foo");
}();
```

If you'd like to know more about IIFEs, check out the following page on Wikipedia: [Immediately Invoked Function Expression](https://en.wikipedia.org/wiki/Immediately_invoked_function_expression)

## See also

- [Functions](../web-javascript/Web-JavaScript-Guide-Functions--4bf49778b1.md)
- [Arrow Functions](../web-javascript/Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md)
