---
title: MDN — return
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/return
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 98fefbe7e7aa02d85d9475356a4c40a947e5007f2db06678a0d48844ee3b055b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 289
---

# MDN — return

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Closures](Web-JavaScript-Guide-Closures--8690251b62.md) · [Warning: unreachable code after return statement](Web-JavaScript-Reference-Errors-Stmt_after_return--20c8acc16d.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) · [Lexical grammar](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/return) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/return/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/return/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-statement`
- browser-compat: `javascript.statements.return`

## Reference text

The **`return`** statement ends function execution and specifies a value to be returned to the function caller.

[MDN InteractiveExample — JavaScript Demo: return statement](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/return)

```js interactive-example
function getRectArea(width, height) {
  if (width > 0 && height > 0) {
    return width * height;
  }
  return 0;
}

console.log(getRectArea(3, 4));
// Expected output: 12

console.log(getRectArea(-3, 4));
// Expected output: 0
```

## Syntax

```js-nolint
return;
return expression;
```

- `expression` *[optional]*
  - : The expression whose value is to be returned. If omitted, `undefined` is returned.

## Description

The `return` statement can only be used within function bodies. When a `return` statement is used in a function body, the execution of the function is stopped. The `return` statement has different effects when placed in different functions:

- In a plain function, the call to that function evaluates to the return value.
- In an async function, the produced promise is resolved with the returned value.
- In a generator function, the produced generator object's `next()` method returns `{ done: true, value: returnedValue }`.
- In an async generator function, the produced async generator object's `next()` method returns a promise fulfilled with `{ done: true, value: returnedValue }`.

If a `return` statement is executed within a [try](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/try///catch) block, its `finally` block, if present, is first executed, before the value is actually returned.

### Automatic semicolon insertion

The syntax forbids line terminators between the `return` keyword and the expression to be returned.

```js-nolint example-bad
return
a + b;
```

The code above is transformed by [automatic semicolon insertion (ASI)](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) into:

```js-nolint
return;
a + b;
```

This makes the function return `undefined` and the `a + b` expression is never evaluated. This may generate [a warning in the console](Web-JavaScript-Reference-Errors-Stmt_after_return--20c8acc16d.md).

To avoid this problem (to prevent ASI), you could use parentheses:

```js-nolint
return (
  a + b
);
```

## Examples

### Interrupt a function

A function immediately stops at the point where `return` is called.

```js
function counter() {
  // Infinite loop
  for (let count = 1; ; count++) {
    console.log(`${count}A`); // Until 5
    if (count === 5) {
      return;
    }
    console.log(`${count}B`); // Until 4
  }
  console.log(`${count}C`); // Never appears
}

counter();

// Logs:
// 1A
// 1B
// 2A
// 2B
// 3A
// 3B
// 4A
// 4B
// 5A
```

### Returning a function

See also the article about [Closures](Web-JavaScript-Guide-Closures--8690251b62.md).

```js
function magic() {
  return function calc(x) {
    return x * 42;
  };
}

const answer = magic();
answer(1337); // 56154
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/return)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/return)

## See also

- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
- [Closures](Web-JavaScript-Guide-Closures--8690251b62.md)
