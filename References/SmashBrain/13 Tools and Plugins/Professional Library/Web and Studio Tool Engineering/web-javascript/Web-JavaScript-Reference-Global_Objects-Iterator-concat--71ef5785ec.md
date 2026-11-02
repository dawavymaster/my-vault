---
title: MDN — Iterator.concat()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/concat
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 11b975ab7747b4b466817b45ac724192a295aa56c414e84f93750759545066fb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 660
---

# MDN — Iterator.concat()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Array.prototype.concat()](Web-JavaScript-Reference-Global_Objects-Array-concat--7933a4282e.md) · [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) · [Iterator() constructor](Web-JavaScript-Reference-Global_Objects-Iterator-Iterator--2ed45464a4.md) · [Iterator.from()](Web-JavaScript-Reference-Global_Objects-Iterator-from--2b37d12ec6.md) · [Map](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) · [Map.prototypeSymbol.iterator()](Web-JavaScript-Reference-Global_Objects-Map-Symbol-iterator--8a866d24f6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/concat) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/iterator/concat/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/iterator/concat/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Iterator.concat`

## Reference text

The **`Iterator.concat()`** static method creates a new [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) object from a list of iterable objects. The new iterator yields the values from each of the input iterables in sequence.

## Syntax

```js-nolint
Iterator.concat(it)
Iterator.concat(it1, it2)
Iterator.concat(it1, it2, /* …, */ itN)
```

### Parameters

- `it1`, `it2`, …, `itN`
  - : An object that implements the [iterable](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) protocol. [Iterators](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) which are not also iterable cannot be passed directly to this method; they must first be wrapped using [Iterator.from()](Web-JavaScript-Reference-Global_Objects-Iterator-from--2b37d12ec6.md).

### Return value

A new [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) object that yields the values from each of the input iterables in sequence.

## Description

The `Iterator.concat()` method is conceptually similar to `Array`'s [`concat()`](Web-JavaScript-Reference-Global_Objects-Array-concat--7933a4282e.md) method, but it operates on any kind of iterable, and returns an iterator instead of an array. This means that the iterables can be lazily iterated, avoiding unnecessary allocation or computation. It also means that, technically, you can [concatenate _infinite iterables_](#concatenating_infinite_iterables), but results from iterables after the first infinite iterable will never be reached.

While each iterable can be infinite, the list of iterables must be finite—and quite limited in number because engines impose a very low limit on the number of function arguments. If you need to concatenate a large—even infinite—number of iterables, use [Iterator.prototype.flatMap()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/flatMap) instead.

```js
function* infiniteIterables() {
  for (let i = 1; ; i++) {
    yield Array(i).fill(i);
  }
}

// BAD:
// Iterator.concat(...infiniteIterables());
// The spread operator never finishes

// GOOD:
const it = infiniteIterables().flatMap((x) => x);
// Infinite sequence of numbers: 1, 2, 2, 3, 3, 3, 4, 4, 4, 4, ...
```

The `Iterator.concat()` method is similar in functionality to the following function, which uses the [`yield*`](Web-JavaScript-Reference-Operators-yield--a42d9e9e4c.md) operator to yield values from each of the input iterables in sequence:

```js
function* concat(...iterables) {
  for (const iterable of iterables) {
    yield* iterable;
  }
}
```

Like `yield*`, `Iterator.concat()` doesn't support arguments that are not iterable (i.e., don't have the `[Symbol.iterator]()` method). This is because `Iterator.concat()` always takes ownership over its iterators and [closes](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) open iterators when the method exits. With iterable arguments, `Iterator.concat()` acquires iterators one-by-one and just closes the current iterator when the iteration is stopped. With iterator arguments, it's not clear whether the caller or `Iterator.concat()` should be responsible for closing the iterators, especially the ones that `Iterator.concat()` hasn't reached, so the method simply disallows non-iterable arguments.

## Examples

### Combining maps

In this example, we create a new [Map](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) that's the union of three other maps. The [Map()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/Map) constructor accepts an iterable of key-value pairs, while the [Map iterator](Web-JavaScript-Reference-Global_Objects-Map-Symbol-iterator--8a866d24f6.md) yields key-value pairs from the map, so just using `Iterator.concat()` on the maps is sufficient to create the new map.

```js
const map1 = new Map([
  ["a", 1],
  ["b", 2],
]);
const map2 = new Map([
  ["c", 3],
  ["d", 4],
]);
const map3 = new Map([
  ["a", 5],
  ["e", 6],
]);

const map = new Map(Iterator.concat(map1, map2, map3));
console.log(map);
// Map(5) {'a' => 5, 'b' => 2, 'c' => 3, 'd' => 4, 'e' => 6}
```

Note that the value of key `"a"` in the resulting map is `5`. This is because the `Map` constructor uses the last value for each key.

### Concatenating infinite iterables

When any of the input iterables is infinite, the resulting iterator will also be infinite. This isn't immediately a problem because iterators can be consumed lazily and closed at any time, but it does mean that iterables after the first infinite iterable will never be reached.

```js
function* it1() {
  yield 1;
  yield 2;
}

function* it2() {
  let i = 3;
  while (true) {
    yield i++;
  }
}

function* it3() {
  yield "done";
}

const it = Iterator.concat(it1(), it2(), it3());
for (const value of it.take(10)) {
  console.log(value); // 1, 2, 3, 4, 5, 6, 7, 8, 9, 10
}
// "done" is never reached
```

### Concatenating iterables of different types

You can concatenate iterables of different types.

```js
const array = [1, 2, 3];
const set = new Set([4, 5, 6]);
function* gen() {
  yield 7;
  yield 8;
  yield 9;
}

const it = Iterator.concat(array, set, gen());
console.log([...it]); // [1, 2, 3, 4, 5, 6, 7, 8, 9]
```

The elements of each iterable can also be of different types, just like arrays.

```js
const array = [1, "two", 3];
const set = new Set([true, {}]);

const it = Iterator.concat(array, set);
console.log([...it]); // [1, "two", 3, true, {}]
```

### Concatenating non-iterable objects

Non-iterable objects throw a `TypeError` when passed to `Iterator.concat()` because they don't have the `[Symbol.iterator]()` method.

```js
const nonIterable = {
  next() {
    return { done: true };
  },
};

const it = Iterator.concat(nonIterable); // TypeError: object is not iterable
```

Because all built-in iterators extend the [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) class, they are all iterable and can be passed to `Iterator.concat()`.

```js
const arrayIterator = [1, 2, 3][Symbol.iterator]();

const it = Iterator.concat(arrayIterator); // No error
```

To pass an iterator that isn't also iterable, you can wrap it using [Iterator.from()](Web-JavaScript-Reference-Global_Objects-Iterator-from--2b37d12ec6.md).

```js
const nonIterable = {
  next() {
    return { done: true };
  },
};

const it = Iterator.concat(Iterator.from(nonIterable)); // No error
```

Another option is to use [Iterator.prototype.flatMap()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/flatMap) instead, which automatically calls `Iterator.from()`. But be careful: you need to call `flatMap()` on an iterator, not on an array, because [Array.prototype.flatMap()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/flatMap) only supports array return values.

```js
const nonIterable = {
  next() {
    return { done: true };
  },
};

const it = [nonIterable].values().flatMap((x) => x); // No error
```

When implementing your own iterators, consider making them iterable by or [subclassing `Iterator`](Web-JavaScript-Reference-Global_Objects-Iterator-Iterator--2ed45464a4.md) or adding a `[Symbol.iterator]()` method that returns `this`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/concat)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/concat)

## See also

- [Polyfill of `Iterator.concat` in `core-js`](https://github.com/zloirock/core-js#iterator-sequencing)
- [es-shims polyfill of `Iterator.concat`](https://www.npmjs.com/package/es-iterator-helpers)
- [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md)
- [Iterator.from()](Web-JavaScript-Reference-Global_Objects-Iterator-from--2b37d12ec6.md)
- [Array.prototype.concat()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/concat)
