---
title: MDN — AsyncIterator
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncIterator
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9a64824147486e440c8125f4a6bc43d543abd303522f5a0945ba38789fa7144e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 388
---

# MDN — AsyncIterator

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableStream](../web-api/Web-API-ReadableStream--7dbce3b88a.md) · [AsyncGenerator](Web-JavaScript-Reference-Global_Objects-AsyncGenerator--66d3b10d86.md) · [AsyncIterator.prototypeSymbol.asyncIterator()](Web-JavaScript-Reference-Global_Objects-AsyncIterator-Symbol-asyn--d43952a011.md) · [Symbol.asyncIterator](Web-JavaScript-Reference-Global_Objects-Symbol-asyncIterator--ac2baf245e.md) · [Symbol.iterator](Web-JavaScript-Reference-Global_Objects-Symbol-iterator--8379820710.md) · [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncIterator) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/asynciterator/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/asynciterator/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.AsyncIterator`

## Reference text

An **`AsyncIterator`** object is an object that conforms to the [async iterator protocol](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) by providing a `next()` method that returns a promise fulfilling to an iterator result object. The `AsyncIterator.prototype` object is a hidden global object that all built-in async iterators inherit from. It provides a [`[Symbol.asyncIterator]()`](Web-JavaScript-Reference-Global_Objects-AsyncIterator-Symbol-asyn--d43952a011.md) method that returns the async iterator object itself, making the async iterator also [async iterable](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md).

Note that `AsyncIterator` is _not_ a global object, although it will be in the future with the [async iterator helpers proposal](https://github.com/tc39/proposal-async-iterator-helpers). The `AsyncIterator.prototype` object shared by all built-in async iterators can be obtained with the following code:

```js
const AsyncIteratorPrototype = Object.getPrototypeOf(
  Object.getPrototypeOf(Object.getPrototypeOf((async function* () {})())),
);
```

## Description

Currently, the only built-in JavaScript async iterator is the [AsyncGenerator](Web-JavaScript-Reference-Global_Objects-AsyncGenerator--66d3b10d86.md) object returned by [async generator functions](Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md). There are some other built-in async iterators in web API, such as the one of a [ReadableStream](../web-api/Web-API-ReadableStream--7dbce3b88a.md).

Each of these async iterators have a distinct prototype object, which defines the `next()` method used by the particular async iterator. All of these prototype objects inherit from `AsyncIterator.prototype`, which provides a [`[Symbol.asyncIterator]()`](Web-JavaScript-Reference-Global_Objects-Symbol-asyncIterator--ac2baf245e.md) method that returns the async iterator object itself, making the async iterator also [async iterable](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md).

> [!NOTE]
> `AsyncIterator.prototype` does not implement [`[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-Symbol-iterator--8379820710.md), so async iterators are not [sync iterable](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) by default.

## Instance methods

- [`AsyncIterator.prototype[Symbol.asyncDispose]()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncIterator/Symbol.asyncDispose)
  - : Calls and awaits the `return()` method of `this`, if it exists. This implements the _async disposable protocol_ and allows it to be disposed when used with [await using](Web-JavaScript-Reference-Statements-await_using--ec53c6a4c4.md).
- [`AsyncIterator.prototype[Symbol.asyncIterator]()`](Web-JavaScript-Reference-Global_Objects-AsyncIterator-Symbol-asyn--d43952a011.md)
  - : Returns the async iterator object itself. This allows async iterator objects to also be async iterable.

## Examples

### Using an async iterator as an async iterable

All built-in async iterators are also async iterable, so you can use them in a `for await...of` loop:

```js
const asyncIterator = (async function* () {
  yield 1;
  yield 2;
  yield 3;
})();
(async () => {
  for await (const value of asyncIterator) {
    console.log(value);
  }
})();
// Logs: 1, 2, 3
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncIterator)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncIterator)

## See also

- [async function*](Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md)
- [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)
