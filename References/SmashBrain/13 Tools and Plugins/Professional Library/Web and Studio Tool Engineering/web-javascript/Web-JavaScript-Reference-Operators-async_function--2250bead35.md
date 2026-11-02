---
title: MDN — async function expression
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/async_function
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ef38c520dcfbde91dfece3ac063458f1df7957bae951e76a534fe24743efe3c3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 382
---

# MDN — async function expression

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IIFE](../glossary/Glossary-IIFE--6942520cf1.md) · [Functions](Web-JavaScript-Guide-Functions--4bf49778b1.md) · [JavaScript modules](Web-JavaScript-Guide-Modules--92a75f8890.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) · [Arrow function expressions](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md) · [AsyncFunction](Web-JavaScript-Reference-Global_Objects-AsyncFunction--52b72222db.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/async_function) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/async_function/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/async_function/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.async_function`

## Reference text

The **`async function`** keywords can be used to define an async function inside an expression.

You can also define async functions using the [`async function` declaration](Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md) or the [arrow syntax](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md).

## Syntax

```js-nolint
async function (param0) {
  statements
}
async function (param0, param1) {
  statements
}
async function (param0, param1, /* …, */ paramN) {
  statements
}

async function name(param0) {
  statements
}
async function name(param0, param1) {
  statements
}
async function name(param0, param1, /* …, */ paramN) {
  statements
}
```

> [!NOTE]
> An [expression statement](Web-JavaScript-Reference-Statements-Expression_statement--773d89b8d2.md) cannot begin with the keywords `async function` to avoid ambiguity with an [`async function` declaration](Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md). The `async function` keywords only begin an expression when they appear in a context that cannot accept statements.

### Parameters

- `name` *[optional]*
  - : The function name. Can be omitted, in which case the function is _anonymous_. The name is only local to the function body.
- `paramN` *[optional]*
  - : The name of a formal parameter for the function. For the parameters' syntax, see the [Functions reference](Web-JavaScript-Guide-Functions--4bf49778b1.md).
- `statements` *[optional]*
  - : The statements which comprise the body of the function.

## Description

An `async function` expression is very similar to, and has almost the same syntax as, an [`async function` declaration](Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md). The main difference between an `async function` expression and an `async function` declaration is the _function name_, which can be omitted in `async function` expressions to create _anonymous_ functions. An `async function` expression can be used as an [IIFE](../glossary/Glossary-IIFE--6942520cf1.md) (Immediately Invoked Function Expression) which runs as soon as it is defined, allowing you to mimic [top-level await](Web-JavaScript-Guide-Modules--92a75f8890.md). See also the chapter about [functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) for more information.

## Examples

### Using async function expression

```js
function resolveAfter2Seconds(x) {
  return new Promise((resolve) => {
    setTimeout(() => {
      resolve(x);
    }, 2000);
  });
}

// async function expression assigned to a variable
const add = async function (x) {
  const a = await resolveAfter2Seconds(20);
  const b = await resolveAfter2Seconds(30);
  return x + a + b;
};

add(10).then((v) => {
  console.log(v); // prints 60 after 4 seconds.
});

// async function expression used as an IIFE
(async function (x) {
  const p1 = resolveAfter2Seconds(20);
  const p2 = resolveAfter2Seconds(30);
  return x + (await p1) + (await p2);
})(10).then((v) => {
  console.log(v); // prints 60 after 2 seconds.
});
```

### Async IIFE

An `async` [IIFE](../glossary/Glossary-IIFE--6942520cf1.md) allows you to use [`await`](Web-JavaScript-Reference-Operators-await--a592a78f72.md) and [`for...await`](Web-JavaScript-Reference-Statements-for-await-of--5254bf718f.md) in contexts where [top-level await](Web-JavaScript-Reference-Operators-await--a592a78f72.md) is not available. Here we use an [arrow function](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md) to define the IIFE, but `async function` expressions can also be used.

```js
const getFileStream = async (url) => {
  // implementation
};

(async () => {
  const stream = await getFileStream("https://domain.name/path/file.ext");
  for await (const chunk of stream) {
    console.log({ chunk });
  }
})();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/async_function)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/async_function)

## See also

- [Functions](Web-JavaScript-Guide-Functions--4bf49778b1.md) guide
- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
- [async function](Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md)
- [AsyncFunction](Web-JavaScript-Reference-Global_Objects-AsyncFunction--52b72222db.md)
- [await](Web-JavaScript-Reference-Operators-await--a592a78f72.md)
