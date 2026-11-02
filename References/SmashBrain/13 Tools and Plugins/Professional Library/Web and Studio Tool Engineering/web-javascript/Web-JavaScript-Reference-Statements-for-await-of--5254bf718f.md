---
title: MDN — for await...of
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for-await...of
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: de36db2575f8ae7df32d78c5ab6be38daca814e96750ccbd09ab89efedf64703
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 891
---

# MDN — for await...of

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript modules](Web-JavaScript-Guide-Modules--92a75f8890.md) · [Generator.prototype.return()](Web-JavaScript-Reference-Global_Objects-Generator-return--a7c8d091f9.md) · [Symbol.asyncIterator](Web-JavaScript-Reference-Global_Objects-Symbol-asyncIterator--ac2baf245e.md) · [Symbol.iterator](Web-JavaScript-Reference-Global_Objects-Symbol-iterator--8379820710.md) · [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) · [Assignment (=)](Web-JavaScript-Reference-Operators-Assignment--49d39c3ff1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for-await...of) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/for-await...of/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/for-await...of/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-statement`
- browser-compat: `javascript.statements.for_await_of`

## Reference text

The **`for await...of`** statement creates a loop iterating over [async iterable objects](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) as well as [sync iterables](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md). This statement can only be used in contexts where [`await`](Web-JavaScript-Reference-Operators-await--a592a78f72.md) can be used, which includes inside an [async function](Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md) body and in a [module](Web-JavaScript-Guide-Modules--92a75f8890.md).

[MDN InteractiveExample — JavaScript Demo: for await...of statement](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for-await...of)

```js interactive-example
async function* foo() {
  yield 1;
  yield 2;
}

(async () => {
  for await (const num of foo()) {
    console.log(num);
    // Expected output: 1

    break; // Closes iterator, triggers return
  }
})();
```

## Syntax

```js-nolint
for await (variable of iterable)
  statement
```

- `variable`
  - : Receives a value from the sequence on each iteration. May be either a declaration with [`const`](Web-JavaScript-Reference-Statements-const--96a2e8d097.md), [`let`](Web-JavaScript-Reference-Statements-let--3f91581b25.md), or [`var`](Web-JavaScript-Reference-Statements-var--473f77edc4.md), or an [assignment](Web-JavaScript-Reference-Operators-Assignment--49d39c3ff1.md) target (e.g., a previously declared variable, an object property, or a [destructuring pattern](Web-JavaScript-Reference-Operators-Destructuring--17422c88e7.md)). Variables declared with `var` are not local to the loop, i.e., they are in the same scope the `for await...of` loop is in.
- `iterable`
  - : An async iterable or sync iterable. The source of the sequence of values on which the loop operates.
- `statement`
  - : A statement to be executed on every iteration. May reference `variable`. You can use a [block statement](Web-JavaScript-Reference-Statements-block--f69bd40e47.md) to execute multiple statements.

## Description

When a `for await...of` loop iterates over an iterable, it first gets the iterable's [`[Symbol.asyncIterator]()`](Web-JavaScript-Reference-Global_Objects-Symbol-asyncIterator--ac2baf245e.md) method and calls it, which returns an [async iterator](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md). If the `@asyncIterator` method does not exist, it then looks for a [`[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-Symbol-iterator--8379820710.md) method, which returns a [sync iterator](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md). The sync iterator returned is then wrapped into an async iterator by wrapping every object returned from the `next()`, `return()`, and `throw()` methods into a resolved or rejected promise, with the `value` property resolved if it's also a promise. The loop then repeatedly calls the final async iterator's [`next()`](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) method and [awaits](Web-JavaScript-Reference-Operators-await--a592a78f72.md) the returned promise, producing the sequence of values to be assigned to `variable`.

A `for await...of` loop exits when the iterator has completed (the awaited `next()` result is an object with `done: true`). Like other looping statements, you can use [control flow statements](Web-JavaScript-Reference-Statements--1d62880966.md) inside `statement`:

- [break](Web-JavaScript-Reference-Statements-break--1b14450b49.md) stops `statement` execution and goes to the first statement after the loop.
- [continue](Web-JavaScript-Reference-Statements-continue--004a2f1a1d.md) stops `statement` execution and goes to the next iteration of the loop.

If the `for await...of` loop exited early (e.g., a `break` statement is encountered or an error is thrown), the [`return()`](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) method of the iterator is called to perform any cleanup. The returned promise is awaited before the loop exits.

`for await...of` generally functions the same as the [`for...of`](Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md) loop and shares many of the same syntax and semantics. There are a few differences:

- `for await...of` works on both sync and async iterables, while `for...of` only works on sync iterables.
- `for await...of` can only be used in contexts where [`await`](Web-JavaScript-Reference-Operators-await--a592a78f72.md) can be used, which includes inside an [async function](Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md) body and in a [module](Web-JavaScript-Guide-Modules--92a75f8890.md). Even when the iterable is sync, the loop still awaits the return value for every iteration, leading to slower execution due to repeated promise unwrapping.
- If the `iterable` is a sync iterable that yields promises, `for await...of` would produce a sequence of resolved values, while `for...of` would produce a sequence of promises.
- For `for await...of`, the `variable` can be the identifier `async` (e.g., `for await (async of foo)`); `for...of` forbids this case.

Like `for...of`, if you use a `using` declaration, then the variable cannot be called `of`:

```js-nolint example-bad
for await (using of of []); // SyntaxError
```

This is to avoid syntax ambiguity with the valid code `for await (using of [])`, before `using` was introduced.

## Examples

### Iterating over async iterables

You can also iterate over an object that explicitly implements async iterable protocol:

```js
const LIMIT = 3;

const asyncIterable = {
  [Symbol.asyncIterator]() {
    let i = 0;
    return {
      next() {
        const done = i === LIMIT;
        const value = done ? undefined : i++;
        return Promise.resolve({ value, done });
      },
      return() {
        // This will be reached if the consumer called 'break' or 'return' early in the loop.
        return { done: true };
      },
    };
  },
};

(async () => {
  for await (const num of asyncIterable) {
    console.log(num);
  }
})();
// 0
// 1
// 2
```

### Iterating over async generators

Since the return values of async generator functions conform to the async iterable protocol,
they can be looped using `for await...of`.

```js
async function* asyncGenerator() {
  let i = 0;
  while (i < 3) {
    yield i++;
  }
}

(async () => {
  for await (const num of asyncGenerator()) {
    console.log(num);
  }
})();
// 0
// 1
// 2
```

For a more concrete example of iterating over an async generator using `for await...of`, consider iterating over data from an API.

This example first creates an async iterable for a stream of data, then uses it to find the size of the response from the API.

```js
async function* streamAsyncIterable(stream) {
  const reader = stream.getReader();
  try {
    while (true) {
      const { done, value } = await reader.read();
      if (done) return;
      yield value;
    }
  } finally {
    reader.releaseLock();
  }
}

// Fetches data from URL and calculates response size using the async generator.
async function getResponseSize(url) {
  const response = await fetch(url);
  // Will hold the size of the response, in bytes.
  let responseSize = 0;
  // The for-await-of loop. Async iterates over each portion of the response.
  for await (const chunk of streamAsyncIterable(response.body)) {
    // Incrementing the total response length.
    responseSize += chunk.length;
  }

  console.log(`Response Size: ${responseSize} bytes`); // "Response Size: 1071472"
  return responseSize;
}
getResponseSize("https://jsonplaceholder.typicode.com/photos");
```

### Iterating over sync iterables and generators

`for await...of` loop also consumes sync iterables and generators. In that case it internally awaits emitted values before assign them to the loop control variable.

```js
function* generator() {
  yield 0;
  yield 1;
  yield Promise.resolve(2);
  yield Promise.resolve(3);
  yield 4;
}

(async () => {
  for await (const num of generator()) {
    console.log(num);
  }
})();
// 0
// 1
// 2
// 3
// 4

// compare with for-of loop:

for (const numOrPromise of generator()) {
  console.log(numOrPromise);
}
// 0
// 1
// Promise { 2 }
// Promise { 3 }
// 4
```

If a sync generator yields a rejected promise, `for await...of` calls the generator's [`return()`](Web-JavaScript-Reference-Global_Objects-Generator-return--a7c8d091f9.md) method before throwing the rejection reason, allowing `finally` blocks within that generator to run.

```js
function* generatorWithRejectedPromises() {
  try {
    yield 0;
    yield 1;
    yield Promise.resolve(2);
    yield Promise.reject(new Error("failed"));
    yield 4;
    throw new Error("throws");
  } finally {
    console.log("called finally");
  }
}

(async () => {
  try {
    for await (const num of generatorWithRejectedPromises()) {
      console.log(num);
    }
  } catch (e) {
    console.log("caught", e);
  }
})();
// 0
// 1
// 2
// called finally
// caught Error: failed
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for-await...of)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for-await...of)

## See also

- [Symbol.asyncIterator](Web-JavaScript-Reference-Global_Objects-Symbol-asyncIterator--ac2baf245e.md)
- [for...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///of)
