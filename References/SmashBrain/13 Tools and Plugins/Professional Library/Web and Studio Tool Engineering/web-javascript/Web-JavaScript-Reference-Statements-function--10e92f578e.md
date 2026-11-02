---
title: MDN — function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/function
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6d99feb5a6747fdfc459442bf55f7aeef1a620db58b091f9ae9c5bf04dd358e0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 643
---

# MDN — function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Hoisting](../glossary/Glossary-Hoisting--c501fe7e98.md) · [Functions](Web-JavaScript-Guide-Functions--4bf49778b1.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) · [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) · [globalThis](Web-JavaScript-Reference-Global_Objects-globalThis--54ab41be58.md) · [function expression](Web-JavaScript-Reference-Operators-function--a458c48745.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/function) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/function/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/function/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-statement`
- browser-compat: `javascript.statements.function`

## Reference text

The **`function`** declaration creates a [binding](https://developer.mozilla.org/en-US/docs/Glossary/binding) of a new function to a given name.

You can also define functions using the [`function` expression](Web-JavaScript-Reference-Operators-function--a458c48745.md).

[MDN InteractiveExample — JavaScript Demo: function declaration](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/function)

```js interactive-example
function calcRectArea(width, height) {
  return width * height;
}

console.log(calcRectArea(5, 6));
// Expected output: 30
```

## Syntax

```js-nolint
function name(param0) {
  statements
}
function name(param0, param1) {
  statements
}
function name(param0, param1, /* …, */ paramN) {
  statements
}
```

### Parameters

- `name`
  - : The function name.
- `param` *[optional]*
  - : The name of a formal parameter for the function. Maximum number of arguments varies in different engines. For the parameters' syntax, see the [Functions reference](Web-JavaScript-Guide-Functions--4bf49778b1.md).
- `statements` *[optional]*
  - : The statements which comprise the body of the function.

## Description

A `function` declaration creates a [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) object. Each time when a function is called, it returns the value specified by the last executed [return](Web-JavaScript-Reference-Statements-return--f386cc4c1c.md) statement, or `undefined` if the end of the function body is reached. See [functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) for detailed information on functions.

`function` declarations behave like a mix of [var](Web-JavaScript-Reference-Statements-var--473f77edc4.md) and [let](Web-JavaScript-Reference-Statements-let--3f91581b25.md):

- Like `let`, in strict mode, [function declarations are scoped to the most closely containing block](#block-level_function_declaration).
- Like `let`, function declarations at the top level of a module or within blocks in strict mode cannot be [redeclared](#redeclarations) by any other declaration.
- Like `var`, function declarations at the top level of a script (strict or non-strict) become properties on [globalThis](Web-JavaScript-Reference-Global_Objects-globalThis--54ab41be58.md). Function declarations at the top level of a script or function body (strict or non-strict) can be redeclared by another `function` or `var`.
- Like both, function declarations can be re-assigned, but you should avoid doing so.
- Unlike either, function declarations are [hoisted](#hoisting) together with its value and can be called anywhere in its scope.

### Block-level function declaration

> [!WARNING]
> In [non-strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md), function declarations inside blocks behave strangely. Only declare functions in blocks if you are in strict mode.

Functions can be conditionally declared — that is, a function statement can be nested within an [`if`](Web-JavaScript-Reference-Statements-if-else--25ca7feb35.md) statement. However, in non-strict mode, the results are inconsistent across implementations.

```js
console.log(
  `'foo' name ${
    "foo" in globalThis ? "is" : "is not"
  } global. typeof foo is ${typeof foo}`,
);
if (false) {
  function foo() {
    return 1;
  }
}

// In Chrome:
// 'foo' name is global. typeof foo is undefined
//
// In Firefox:
// 'foo' name is global. typeof foo is undefined
//
// In Safari:
// 'foo' name is global. typeof foo is function
```

The scoping and hoisting effect won't change regardless of whether the `if` body is actually executed.

```js
console.log(
  `'foo' name ${
    "foo" in globalThis ? "is" : "is not"
  } global. typeof foo is ${typeof foo}`,
);
if (true) {
  function foo() {
    return 1;
  }
}

// In Chrome:
// 'foo' name is global. typeof foo is undefined
//
// In Firefox:
// 'foo' name is global. typeof foo is undefined
//
// In Safari:
// 'foo' name is global. typeof foo is function
```

In [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md), [block](Web-JavaScript-Reference-Statements-block--f69bd40e47.md)-level function declarations are scoped to that block and are hoisted to the top of the block.

```js
"use strict";

{
  foo(); // Logs "foo"
  function foo() {
    console.log("foo");
  }
}

console.log(
  `'foo' name ${
    "foo" in globalThis ? "is" : "is not"
  } global. typeof foo is ${typeof foo}`,
);
// 'foo' name is not global. typeof foo is undefined
```

### Hoisting

Function declarations in JavaScript are [hoisted](../glossary/Glossary-Hoisting--c501fe7e98.md) to the top of the enclosing function or global scope. You can use the function before you declared it:

```js
hoisted(); // Logs "foo"

function hoisted() {
  console.log("foo");
}
```

Note that [function expressions](Web-JavaScript-Reference-Operators-function--a458c48745.md) are not hoisted:

```js
notHoisted(); // TypeError: notHoisted is not a function

var notHoisted = function () {
  console.log("bar");
};
```

### Redeclarations

Whether `function` declarations can be redeclared in the same scope depends on what scope it's contained in.

At the top level of a script, `function` declarations behave like `var` and can be redeclared by another `function` or `var` but not by [let](Web-JavaScript-Reference-Statements-let--3f91581b25.md), [const](Web-JavaScript-Reference-Statements-const--96a2e8d097.md), or [class](Web-JavaScript-Reference-Statements-class--d25325ef06.md).

```js-nolint example-bad
function a(b) {}
function a(b, c) {}
console.log(a.length); // 2
let a = 2; // SyntaxError: Identifier 'a' has already been declared
```

When `function` declarations are redeclared by `var`, the `var` declaration's initializer always overrides the function's value, regardless of their relative position. This is because function declarations are hoisted before any initializer gets evaluated, so the initializer comes later and overrides the value.

```js
var a = 1;
function a() {}
console.log(a); // 1
```

At the top level of a function's body, `function` also behaves like `var` and can be redeclared or have the same name as a parameter.

```js
function foo(a) {
  function a() {}
  console.log(typeof a);
}

foo(2); // Logs "function"
```

At the top level of a module or a block in strict mode, `function` declarations behave like `let` and cannot be redeclared by any other declaration.

```js-nolint example-bad
// Assuming current source is a module
function foo() {}
function foo() {} // SyntaxError: Identifier 'foo' has already been declared
```

```js-nolint example-bad
"use strict";
{
  function foo() {}
  function foo() {} // SyntaxError: Identifier 'foo' has already been declared
}
```

A `function` declaration within a `catch` block cannot have the same name as the `catch`-bound identifier, even in non-strict mode.

```js-nolint example-bad
try {
} catch (e) {
  function e() {} // SyntaxError: Identifier 'e' has already been declared
}
```

## Examples

### Using function

The following code declares a function that returns the total amount of sales, when given the number of units sold of three products.

```js
function calcSales(unitsA, unitsB, unitsC) {
  return unitsA * 79 + unitsB * 129 + unitsC * 699;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/function)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/function)

## See also

- [Functions](Web-JavaScript-Guide-Functions--4bf49778b1.md) guide
- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
- [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md)
- [`function` expression](Web-JavaScript-Reference-Operators-function--a458c48745.md)
- [function*](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md)
- [async function](Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md)
- [async function*](Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md)
