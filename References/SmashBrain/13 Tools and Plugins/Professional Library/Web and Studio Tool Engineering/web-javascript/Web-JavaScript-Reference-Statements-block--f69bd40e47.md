---
title: MDN — Block statement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/block
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a3c31349ced04296410a2931f441c796639d5834baaac1f890be776e0bc4385d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 532
---

# MDN — Block statement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IIFE](../glossary/Glossary-IIFE--6942520cf1.md) · [JavaScript resource management](Web-JavaScript-Guide-Resource_management--b18dba96bc.md) · [await using](Web-JavaScript-Reference-Statements-await_using--ec53c6a4c4.md) · [class](Web-JavaScript-Reference-Statements-class--d25325ef06.md) · [const](Web-JavaScript-Reference-Statements-const--96a2e8d097.md) · [for](Web-JavaScript-Reference-Statements-for--16c4536db3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/block) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/block/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/block/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-statement`
- browser-compat: `javascript.statements.block`

## Reference text

A **block statement** is used to group zero or more statements. The block is delimited by a pair of braces ("curly braces") and contains a list of zero or more statements and declarations.

[MDN InteractiveExample — JavaScript Demo: Block statement](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/block)

```js interactive-example
var x = 1;
let y = 1;

if (true) {
  var x = 2;
  let y = 2;
}

console.log(x);
// Expected output: 2

console.log(y);
// Expected output: 1
```

## Syntax

```js-nolint
{
  StatementList
}
```

- `StatementList`
  - : Statements and declarations grouped within the block statement.

## Description

The block statement is often called the _compound statement_ in other languages. It allows you to use multiple statements where JavaScript expects only one statement. Combining statements into blocks is a common practice in JavaScript, especially when used in association with control flow statements like [if...else](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/if///else) and [for](Web-JavaScript-Reference-Statements-for--16c4536db3.md). The opposite behavior is possible using an [empty statement](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/Empty), where you provide no statement, although one is required.

In addition, combined with block-scoped declarations like [`let`](Web-JavaScript-Reference-Statements-let--3f91581b25.md), [`const`](Web-JavaScript-Reference-Statements-const--96a2e8d097.md), and [`class`](Web-JavaScript-Reference-Statements-class--d25325ef06.md), blocks can prevent temporary variables from polluting the global namespace, just like [IIFEs](../glossary/Glossary-IIFE--6942520cf1.md) do.

### Block scoping rules with var or function declaration in non-strict mode

Variables declared with `var` or created by [function declarations](Web-JavaScript-Reference-Statements-function--10e92f578e.md) in non-strict mode **do not** have block scope. Variables introduced within a block are scoped to the containing function or script, and the effects of setting them persist beyond the block itself. For example:

```js
var x = 1;
{
  var x = 2;
}
console.log(x); // 2
```

This logs 2 because the `var x` statement within the block is in the same scope as the `var x` statement before the block.

In non-strict code, function declarations inside blocks behave strangely. Do not use them.

### Block scoping rules with let, const, class, or function declaration in strict mode

By contrast, identifiers declared with [`let`](Web-JavaScript-Reference-Statements-let--3f91581b25.md), [`const`](Web-JavaScript-Reference-Statements-const--96a2e8d097.md), and [`class`](Web-JavaScript-Reference-Statements-class--d25325ef06.md) do have block scope:

```js
let x = 1;
{
  let x = 2;
}
console.log(x); // 1
```

The `x = 2` is limited in scope to the block in which it was defined.

The same is true of `const`:

```js
const c = 1;
{
  const c = 2;
}
console.log(c); // 1; does not throw SyntaxError
```

Note that the block-scoped `const c = 2` _does not_ throw a `SyntaxError: Identifier 'c' has already been declared` because it can be declared uniquely within the block.

In [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md), function declarations inside blocks are scoped to that block and are hoisted to the top of the block.

```js
"use strict";

{
  foo(); // Logs "foo"
  function foo() {
    console.log("foo");
  }
}

foo(); // ReferenceError: foo is not defined
```

## Examples

### Using a block statement as the body of a for loop

A [`for`](Web-JavaScript-Reference-Statements-for--16c4536db3.md) loop accepts a single statement as its body.

```js
for (let i = 0; i < 10; i++) console.log(i);
```

If you want to use more than one statement in the loop body, you can group them into one block statement:

```js
for (let i = 0; i < 10; i++) {
  console.log(i);
  console.log(i ** 2);
}
```

### Using a block statement to encapsulate data

`let` and `const` declarations are scoped to the containing block. This allows you to hide data from the global scope without wrapping it in a function.

```js
let sector;
{
  // These variables are scoped to this block and are not
  // accessible after the block
  const angle = Math.PI / 3;
  const radius = 10;
  sector = {
    radius,
    angle,
    area: (angle / 2) * radius ** 2,
    perimeter: 2 * radius + angle * radius,
  };
}
console.log(sector);
// {
//   radius: 10,
//   angle: 1.0471975511965976,
//   area: 52.35987755982988,
//   perimeter: 30.471975511965976
// }
console.log(typeof radius); // "undefined"
```

### `using` declarations in a block

You can declare variables with [using](Web-JavaScript-Reference-Statements-using--cd04f8c211.md) or [await using](Web-JavaScript-Reference-Statements-await_using--ec53c6a4c4.md) in a block, which causes the object stored in the variable to be disposed when control exits the block. For more information, see [resource management](Web-JavaScript-Guide-Resource_management--b18dba96bc.md).

```js
{
  using reader1 = stream1.getReader();
  using reader2 = stream2.getReader();

  // do something with reader1 and reader2

  // Before we exit the block, reader1 and reader2 are automatically released
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/block)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/block)

## See also

- [while](Web-JavaScript-Reference-Statements-while--5c94a23f0b.md)
- [if...else](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/if///else)
- [let](Web-JavaScript-Reference-Statements-let--3f91581b25.md)
