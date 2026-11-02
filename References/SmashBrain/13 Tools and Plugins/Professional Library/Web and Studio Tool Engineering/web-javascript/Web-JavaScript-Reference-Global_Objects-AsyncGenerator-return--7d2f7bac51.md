---
title: MDN — AsyncGenerator.prototype.return()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGenerator/return
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dced723c012e699269e8c54a5c4fdeb681ca1443b9f1f8d855d25261134b3916
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 381
---

# MDN — AsyncGenerator.prototype.return()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Iterators and generators](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md) · [AsyncGenerator](Web-JavaScript-Reference-Global_Objects-AsyncGenerator--66d3b10d86.md) · [AsyncGenerator.prototype.next()](Web-JavaScript-Reference-Global_Objects-AsyncGenerator-next--44f063a0d9.md) · [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) · [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [async function*](Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGenerator/return) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/asyncgenerator/return/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/asyncgenerator/return/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.AsyncGenerator.return`

## Reference text

The **`return()`** method of [AsyncGenerator](Web-JavaScript-Reference-Global_Objects-AsyncGenerator--66d3b10d86.md) instances acts as if a `return` statement is inserted in the generator's body at the current suspended position, which finishes the generator and allows the generator to perform any cleanup tasks when combined with a [`try...finally`](Web-JavaScript-Reference-Statements-try-catch--146f024942.md) block.

## Syntax

```js-nolint
asyncGeneratorInstance.return()
asyncGeneratorInstance.return(value)
```

### Parameters

- `value` *[optional]*
  - : The value to return.

### Return value

A [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves with an [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) with two properties:

- `done`
  - : A boolean value:
    - `true` if the generator function's control flow has reached the end.
    - `false` if the generator function's control flow hasn't reached the end and can produce more values. This can only happen if the `return` is captured in a [`try...finally`](Web-JavaScript-Reference-Statements-try-catch--146f024942.md) and there are more `yield` expressions in the `finally` block.
- `value`
  - : The value that is given as an argument, or, if the `yield` expression is wrapped in a [`try...finally`](Web-JavaScript-Reference-Statements-try-catch--146f024942.md), the value yielded/returned from the `finally` block.

## Description

The `return()` method, when called, can be seen as if a `return value;` statement is inserted in the generator's body at the current suspended position, where `value` is the value passed to the `return()` method. Therefore, in a typical flow, calling `return(value)` will return `{ done: true, value: value }`. However, if the `yield` expression is wrapped in a `try...finally` block, the control flow doesn't exit the function body, but proceeds to the `finally` block instead. In this case, the value returned may be different, and `done` may even be `false`, if there are more `yield` expressions within the `finally` block.

## Examples

### Using return()

The following example shows an async generator and the `return` method.

```js
// An async task. Pretend it's doing something more useful
// in practice.
function delayedValue(time, value) {
  return new Promise((resolve, reject) => {
    setTimeout(() => resolve(value), time);
  });
}

async function* createAsyncGenerator() {
  yield delayedValue(500, 1);
  yield delayedValue(500, 2);
  yield delayedValue(500, 3);
}

const asyncGen = createAsyncGenerator();
asyncGen.next().then((res) => console.log(res)); // { value: 1, done: false }
asyncGen.return("foo").then((res) => console.log(res)); // { value: "foo", done: true }
asyncGen.next().then((res) => console.log(res)); // { value: undefined, done: true }
```

### Using return() once a generator is complete

If no `value` argument is passed into the `return()` method, the promise will resolve as if the [next()](Web-JavaScript-Reference-Global_Objects-AsyncGenerator-next--44f063a0d9.md) method has been called. In this example the generator has completed, so the value returned is `undefined`.

`return()` can still be called after the generator is in a "completed" state, however the generator will stay in this state.

```js
async function* createAsyncGenerator() {
  yield Promise.resolve(1);
  yield await Promise.resolve(2);
  yield 3;
}
const asyncGen = createAsyncGenerator();
asyncGen.next().then((res) => console.log(res)); // { value: 1, done: false }
asyncGen.next().then((res) => console.log(res)); // { value: 2, done: false }
asyncGen.next().then((res) => console.log(res)); // { value: 3, done: false }
// value is returned undefined, as no value is passed and generator is 'done'
asyncGen.return().then((res) => console.log(res)); // { value: undefined, done: true }
// we can still return a value once the generator is complete
asyncGen.return(1).then((res) => console.log(res)); // { value: 1, done: true }
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGenerator/return)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGenerator/return)

## See also

- [async function*](Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md)
- [Iterators and generators](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md) guide
