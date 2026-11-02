---
title: MDN — Array.fromAsync()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/fromAsync
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4c4d06cd3bb21ae251867f4aec81e1b586845e9b12812eee541a206e81177a3a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 740
---

# MDN — Array.fromAsync()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableStream](../web-api/Web-API-ReadableStream--7dbce3b88a.md) · [Indexed collections](Web-JavaScript-Guide-Indexed_collections--2895461269.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Array() constructor](Web-JavaScript-Reference-Global_Objects-Array-Array--dd2655bada.md) · [Array.from()](Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md) · [Array.of()](Web-JavaScript-Reference-Global_Objects-Array-of--06e7c1ddb7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/fromAsync) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/array/fromasync/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/array/fromasync/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Array.fromAsync`

## Reference text

The **`Array.fromAsync()`** static method creates a new, shallow-copied `Array` instance from an [async iterable](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md), [iterable](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md), or [array-like](Web-JavaScript-Guide-Indexed_collections--2895461269.md) object.

## Syntax

```js-nolint
Array.fromAsync(items)
Array.fromAsync(items, mapFn)
Array.fromAsync(items, mapFn, thisArg)
```

### Parameters

- `items`
  - : An async iterable, iterable, or array-like object to convert to an array.
- `mapFn` *[optional]*
  - : A function to call on every element of the array. If provided, every value to be added to the array is first passed through this function, and `mapFn`'s return value is added to the array instead (after being [awaited](Web-JavaScript-Reference-Operators-await--a592a78f72.md)). The function is called with the following arguments:
    - `element`
      - : The current element being processed in the array. If `items` is a sync iterable or array-like object, then all elements are first [awaited](Web-JavaScript-Reference-Operators-await--a592a78f72.md), and `element` will never be a [thenable](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md). If `items` is an async iterable, then each yielded value is passed as-is.
    - `index`
      - : The index of the current element being processed in the array.
- `thisArg` *[optional]*
  - : Value to use as `this` when executing `mapFn`.

### Return value

A new [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) whose fulfillment value is a new [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) instance.

## Description

`Array.fromAsync()` lets you create arrays from:

- [async iterable objects](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) (objects such as [ReadableStream](../web-api/Web-API-ReadableStream--7dbce3b88a.md) and [AsyncGenerator](Web-JavaScript-Reference-Global_Objects-AsyncGenerator--66d3b10d86.md)); or, if the object is not async iterable,
- [iterable objects](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) (objects such as [Map](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) and [Set](Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md)); or, if the object is not iterable,
- array-like objects (objects with a `length` property and indexed elements).

`Array.fromAsync()` iterates the async iterable in a fashion very similar to [for await...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for-await///of). `Array.fromAsync(items)` is generally equivalent to the following code, if `items` is an async iterable or sync iterable:

```js
const result = [];
for await (const element of items) {
  result.push(element);
}
```

`Array.fromAsync()` is almost equivalent to [Array.from()](Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md) in terms of behavior, except the following:

- `Array.fromAsync()` handles async iterable objects.
- `Array.fromAsync()` returns a [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills to the array instance.
- If `Array.fromAsync()` is called with a non-async iterable object, each element to be added to the array is first [awaited](Web-JavaScript-Reference-Operators-await--a592a78f72.md).
- If a `mapFn` is provided, its output is also internally awaited.

`Array.fromAsync()` and [Promise.all()](Web-JavaScript-Reference-Global_Objects-Promise-all--c9d16d362c.md) can both turn an iterable of promises into a promise of an array. However, there are two key differences:

- `Array.fromAsync()` awaits each value yielded from the object sequentially. `Promise.all()` awaits all values concurrently.
- `Array.fromAsync()` iterates the iterable lazily, and doesn't retrieve the next value until the current one is settled. `Promise.all()` retrieves all values in advance and awaits them all.

## Examples

### Array from an async iterable

```js
const asyncIterable = (async function* () {
  for (let i = 0; i < 5; i++) {
    await new Promise((resolve) => setTimeout(resolve, 10 * i));
    yield i;
  }
})();

Array.fromAsync(asyncIterable).then((array) => console.log(array));
// [0, 1, 2, 3, 4]
```

When `items` is an async iterable where each result's `value` is also a promise, then those promises are added to the resulting array without being awaited. This is consistent with the behavior of `for await...of`.

```js
function createAsyncIter() {
  let i = 0;
  return {
    [Symbol.asyncIterator]() {
      return {
        async next() {
          if (i > 2) return { done: true };
          i++;
          return { value: Promise.resolve(i), done: false };
        },
      };
    },
  };
}

Array.fromAsync(createAsyncIter()).then((array) => console.log(array));
// (3) [Promise, Promise, Promise]
```

> [!NOTE]
> In practice, you will rarely encounter an async iterable that yields promises, because if you implement it using an [async generator function](Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md), then the [`yield`](Web-JavaScript-Reference-Operators-yield--a7531ad823.md) expression automatically unwraps promises.

### Array from a sync iterable

```js
Array.fromAsync(
  new Map([
    [1, 2],
    [3, 4],
  ]),
).then((array) => console.log(array));
// [[1, 2], [3, 4]]
```

### Array from a sync iterable that yields promises

```js
Array.fromAsync(
  new Set([Promise.resolve(1), Promise.resolve(2), Promise.resolve(3)]),
).then((array) => console.log(array));
// [1, 2, 3]
```

### Array from an array-like object of promises

```js
Array.fromAsync({
  length: 3,
  0: Promise.resolve(1),
  1: Promise.resolve(2),
  2: Promise.resolve(3),
}).then((array) => console.log(array));
// [1, 2, 3]
```

### Using mapFn with a sync iterable

When `items` is a sync iterable or array-like object, both the input and output of `mapFn` are awaited internally by `Array.fromAsync()`.

```js
function delayedValue(v) {
  return new Promise((resolve) => setTimeout(() => resolve(v), 100));
}

Array.fromAsync(
  [delayedValue(1), delayedValue(2), delayedValue(3)],
  (element) => delayedValue(element * 2),
).then((array) => console.log(array));
// [2, 4, 6]
```

### Using mapFn with an async iterable

When `items` is an async iterable, the input to `mapFn` is not awaited, but the output is. Using the same `createAsyncIter` function as above:

```js
Array.fromAsync(createAsyncIter(), async (element) => (await element) * 2).then(
  (array) => console.log(array),
);
// [2, 4, 6]
```

Curiously, this means that `Array.fromAsync(createAsyncIter())` is not equivalent to `Array.fromAsync(createAsyncIter(), (element) => element)`, because the latter awaits each yielded value, while the former does not.

```js
Array.fromAsync(createAsyncIter(), (element) => element).then((array) =>
  console.log(array),
);
// [1, 2, 3]
```

### Comparison with Promise.all()

`Array.fromAsync()` awaits each value yielded from the object sequentially. `Promise.all()` awaits all values concurrently.

```js
function* makeIterableOfPromises() {
  for (let i = 0; i < 5; i++) {
    yield new Promise((resolve) => setTimeout(resolve, 100));
  }
}

(async () => {
  console.time("Array.fromAsync() time");
  await Array.fromAsync(makeIterableOfPromises());
  console.timeEnd("Array.fromAsync() time");
  // Array.fromAsync() time: 503.610ms

  console.time("Promise.all() time");
  await Promise.all(makeIterableOfPromises());
  console.timeEnd("Promise.all() time");
  // Promise.all() time: 101.728ms
})();
```

### Closing sync iterables on rejection

Similar to [`for await...of`](Web-JavaScript-Reference-Statements-for-await-of--5254bf718f.md), if the object being iterated is a sync iterable, and a yielded promise rejects, the `return()` method of the underlying iterator will be called, if one exists, to allow the iterator to perform cleanup.

```js
function* generatorWithRejectedPromises() {
  try {
    yield 0;
    yield Promise.reject(new Error("error"));
  } finally {
    console.log("called finally");
  }
}

(async () => {
  try {
    await Array.fromAsync(generatorWithRejectedPromises());
  } catch (e) {
    console.log("caught", e);
  }
})();
// called finally
// caught Error: error
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/fromAsync)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/fromAsync)

## See also

- [Polyfill of `Array.fromAsync` in `core-js`](https://github.com/zloirock/core-js#arrayfromasync)
- [Indexed collections](Web-JavaScript-Guide-Indexed_collections--2895461269.md) guide
- [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)
- [Array()](Web-JavaScript-Reference-Global_Objects-Array-Array--dd2655bada.md)
- [Array.of()](Web-JavaScript-Reference-Global_Objects-Array-of--06e7c1ddb7.md)
- [Array.from()](Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md)
- [for await...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for-await///of)
