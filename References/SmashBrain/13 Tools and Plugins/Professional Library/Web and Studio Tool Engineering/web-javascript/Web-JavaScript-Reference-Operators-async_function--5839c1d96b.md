---
title: MDN — async function* expression
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/async_function*
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d58eb024943e97604f6cdb60d49466a39629c815b4c9166efe0175eb5f44df93
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 326
---

# MDN — async function* expression

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IIFE](../glossary/Glossary-IIFE--6942520cf1.md) · [Functions](Web-JavaScript-Guide-Functions--4bf49778b1.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) · [AsyncGeneratorFunction](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction--e908316d5f.md) · [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) · [yield](Web-JavaScript-Reference-Operators-yield--a7531ad823.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/async_function*) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/async_function_star_/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/async_function_star_/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.async_generator_function`

## Reference text

The **`async function*`** keywords can be used to define an async generator function inside an expression.

You can also define async generator functions using the [`async function*` declaration](Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md).

[MDN InteractiveExample — JavaScript Demo: async function* expression](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/async_function*)

```js interactive-example
async function joinAll(generator) {
  let str = "";
  for await (const val of generator()) {
    str += val;
  }
  return str;
}
joinAll(async function* () {
  yield await Promise.resolve("a");
  yield await Promise.resolve("b");
  yield await Promise.resolve("c");
}).then((str) => console.log(str));
// Expected output: "abc"
```

## Syntax

```js-nolint
async function* (param0) {
  statements
}
async function* (param0, param1) {
  statements
}
async function* (param0, param1, /* …, */ paramN) {
  statements
}

async function* name(param0) {
  statements
}
async function* name(param0, param1) {
  statements
}
async function* name(param0, param1, /* …, */ paramN) {
  statements
}
```

> [!NOTE]
> An [expression statement](Web-JavaScript-Reference-Statements-Expression_statement--773d89b8d2.md) cannot begin with the keywords `async function` to avoid ambiguity with an [`async function*` declaration](Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md). The `async function` keywords only begin an expression when they appear in a context that cannot accept statements.

### Parameters

- `name` *[optional]*
  - : The function name. Can be omitted, in which case the function is _anonymous_. The name is only local to the function body.
- `paramN` *[optional]*
  - : The name of a formal parameter for the function. For the parameters' syntax, see the [Functions reference](Web-JavaScript-Guide-Functions--4bf49778b1.md).
- `statements` *[optional]*
  - : The statements which comprise the body of the function.

## Description

An `async function*` expression is very similar to, and has almost the same syntax as, an [`async function*` declaration](Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md). The main difference between an `async function*` expression and an `async function*` declaration is the _function name_, which can be omitted in `async function*` expressions to create _anonymous_ functions. An `async function*` expression can be used as an [IIFE](../glossary/Glossary-IIFE--6942520cf1.md) (Immediately Invoked Function Expression) which runs as soon as it is defined, allowing you to create an ad-hoc [async iterable object](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md). See also the chapter about [functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) for more information.

## Examples

### Using async function\* expression

The following example defines an unnamed asynchronous generator function and assigns it to `x`. The function yields the square of its argument:

```js
const x = async function* (y) {
  yield Promise.resolve(y * y);
};
x(6)
  .next()
  .then((res) => console.log(res.value)); // 36
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/async_function*)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/async_function*)

## See also

- [Functions](Web-JavaScript-Guide-Functions--4bf49778b1.md) guide
- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
- [async function*](Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md)
- [AsyncGeneratorFunction](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction--e908316d5f.md)
- [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)
- [yield](Web-JavaScript-Reference-Operators-yield--a7531ad823.md)
- [yield*](Web-JavaScript-Reference-Operators-yield--a42d9e9e4c.md)
