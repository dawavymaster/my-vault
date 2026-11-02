---
title: MDN — Iterator
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d0968b746e72c95706813e55f9bdd42440f74522ce5655cbcdcbdcf430f37010
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1812
---

# MDN — Iterator

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [FontFaceSet](../web-api/Web-API-FontFaceSet--82dc585964.md) · [Headers](../web-api/Web-API-Headers--e883701e06.md) · [NodeIterator](../web-api/Web-API-NodeIterator--7dfaf734bb.md) · [NodeList](../web-api/Web-API-NodeList--2c2c092e66.md) · [extends](Web-JavaScript-Reference-Classes-extends--926d1af8c5.md) · [argumentsSymbol.iterator()](Web-JavaScript-Reference-Functions-arguments-Symbol-iterator--28bd05b338.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/iterator/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/iterator/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.Iterator`

## Reference text

An **`Iterator`** object is an object that conforms to the [iterator protocol](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) by providing a `next()` method that returns an iterator result object. All built-in iterators inherit from the `Iterator` class. The `Iterator` class provides a [`[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-Iterator-Symbol-iterator--c7a118ceb6.md) method that returns the iterator object itself, making the iterator also [iterable](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md). It also provides some helper methods for working with iterators.

## Description

The following are all built-in JavaScript iterators:

- The _Array Iterator_ returned by [Array.prototype.values()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/values), [Array.prototype.keys()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/keys), [Array.prototype.entries()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/entries), [`Array.prototype[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-Array-Symbol-iterator--49397bd8e0.md), [TypedArray.prototype.values()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray/prototype/values), [TypedArray.prototype.keys()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray/prototype/keys), [TypedArray.prototype.entries()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray/prototype/entries), [`TypedArray.prototype[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-TypedArray-Symbol-iterato--d1461a3586.md), and [`arguments[Symbol.iterator]()`](Web-JavaScript-Reference-Functions-arguments-Symbol-iterator--28bd05b338.md).
- The _String Iterator_ returned by [`String.prototype[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-String-Symbol-iterator--e2b207dd15.md).
- The _Map Iterator_ returned by [Map.prototype.values()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/values), [Map.prototype.keys()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/keys), [Map.prototype.entries()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/entries), and [`Map.prototype[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-Map-Symbol-iterator--8a866d24f6.md).
- The _Set Iterator_ returned by [Set.prototype.values()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/prototype/values), [Set.prototype.keys()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/prototype/keys), [Set.prototype.entries()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/prototype/entries), and [`Set.prototype[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-Set-Symbol-iterator--e31eb06c25.md).
- The _RegExp String Iterator_ returned by [`RegExp.prototype[Symbol.matchAll]()`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-matchAll--3061c34a38.md) and [String.prototype.matchAll()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/matchAll).
- The [Generator](Web-JavaScript-Reference-Global_Objects-Generator--56af488477.md) object returned by [generator functions](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md).
- The _Segments Iterator_ returned by the [`[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-Intl-Segmenter-segment-Se--682c935a96.md) method of the [`Segments`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter/segment/Segments) object returned by [`Intl.Segmenter.prototype.segment()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter/segment).
- The _Iterator Helper_ returned by iterator helper methods such as [Iterator.prototype.filter()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/filter) and [Iterator.prototype.map()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/map).

Web APIs may return iterators too. Some reuse core JavaScript iterators while others define their own iterators. For example:

- [Array-Like](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) objects such as [`NodeList`](../web-api/Web-API-NodeList--2c2c092e66.md) return an _Array Iterator_ from their respective methods `keys()`, `values()`, `entries()`, and `[Symbol.iterator]()`.
- [Map-Like](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) objects from Web APIs such as [`Headers`](../web-api/Web-API-Headers--e883701e06.md) return their own iterator type like _Headers Iterator_ from their respective methods `keys()`, `values()`, `entries()`, and `[Symbol.iterator]()`.
- [Set-Like](Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md) objects from Web APIs such as [`FontFaceSet`](../web-api/Web-API-FontFaceSet--82dc585964.md) return their own iterator type like _FontFaceSet Iterator_ from their respective methods `keys()`, `values()`, `entries()`, and `[Symbol.iterator]()`.

> [!NOTE]
> [`NodeIterator`](../web-api/Web-API-NodeIterator--7dfaf734bb.md) and other old interfaces are named as such but do not conform to the [iterator protocol](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) or [iterable protocol](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md).

Each of these iterators have a distinct prototype object, which defines the `next()` method used by the particular iterator. For example, all string iterator objects inherit from a hidden object `StringIteratorPrototype`, which has a `next()` method that iterates this string by code points. `StringIteratorPrototype` also has a [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property whose initial value is the string `"String Iterator"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString). Similarly, other iterator prototypes also have their own `[Symbol.toStringTag]` values, which are the same as the names given above.

All of these prototype objects inherit from `Iterator.prototype`, which provides a [`[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-Symbol-iterator--8379820710.md) method that returns the iterator object itself, making the iterator also [iterable](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md).

### Iterator helper methods

> [!NOTE]
> These methods are _iterator_ helpers, not _iterable_ helpers, because the only requirement for an object to be iterable is just the presence of a `[Symbol.iterator]()` method. There is no shared prototype to install these methods on.

The `Iterator` class itself provides some helper methods for working with iterators. For example, you may be tempted to do the following:

```js
const nameToDeposit = new Map([
  ["Anne", 1000],
  ["Bert", 1500],
  ["Carl", 2000],
]);

const totalDeposit = [...nameToDeposit.values()].reduce((a, b) => a + b);
```

This first converts the iterator returned by [Map.prototype.values()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/values) to an array, then uses the [Array.prototype.reduce()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/reduce) method to calculate the sum. However, this both creates an intermediate array and iterates the array twice. Instead, you can use the `reduce()` method of the iterator itself:

```js
const totalDeposit = nameToDeposit.values().reduce((a, b) => a + b);
```

This method may be more efficient, especially memory-wise, because it only iterates the iterator once, without memorizing any intermediate values. Iterator helper methods are necessary to work with infinite iterators:

```js
function* fibonacci() {
  let current = 1;
  let next = 1;
  while (true) {
    yield current;
    [current, next] = [next, current + next];
  }
}

const seq = fibonacci();
const firstThreeDigitTerm = seq.find((n) => n >= 100);
```

You cannot convert `seq` to an array, because it is infinite. Instead, you can use the `find()` method of the iterator itself, which only iterates `seq` as far as necessary to find the first value that satisfies the condition.

You will find many iterator methods analogous to array methods, such as:

| Iterator method                             | Array method                             |
| ------------------------------------------- | ---------------------------------------- |
| [Iterator.prototype.every()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/every)    | [Array.prototype.every()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/every)    |
| [Iterator.prototype.filter()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/filter)   | [Array.prototype.filter()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/filter)   |
| [Iterator.prototype.find()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/find)     | [Array.prototype.find()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/find)     |
| [Iterator.prototype.flatMap()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/flatMap)  | [Array.prototype.flatMap()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/flatMap)  |
| [Iterator.prototype.forEach()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/forEach)  | [Array.prototype.forEach()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/forEach)  |
| [Iterator.prototype.includes()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/includes) | [Array.prototype.includes()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/includes) |
| [Iterator.prototype.join()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/join)     | [Array.prototype.join()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/join)     |
| [Iterator.prototype.map()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/map)      | [Array.prototype.map()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/map)      |
| [Iterator.prototype.reduce()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/reduce)   | [Array.prototype.reduce()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/reduce)   |
| [Iterator.prototype.some()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/some)     | [Array.prototype.some()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/some)     |

[Iterator.prototype.drop()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/drop) and [Iterator.prototype.take()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/take) combined are somewhat analogous to [Array.prototype.slice()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/slice).

### Iterator helper objects

> [!NOTE]
> _Iterator helper objects_ and _iterator helper methods_ are two different concepts. An Iterator helper object is detectable at runtime, while "iterator helper method" is just a name for a set of methods for comprehension. _Iterator helper_ may refer to either the object or the method, depending on the context.

Among the iterator helper methods, [filter()](Web-JavaScript-Reference-Global_Objects-Iterator-filter--064397fbca.md), [flatMap()](Web-JavaScript-Reference-Global_Objects-Iterator-flatMap--d896414d67.md), [map()](Web-JavaScript-Reference-Global_Objects-Iterator-map--adb2fec512.md), [drop()](Web-JavaScript-Reference-Global_Objects-Iterator-drop--8e35856772.md), and [take()](Web-JavaScript-Reference-Global_Objects-Iterator-take--57123d2081.md) return a new _Iterator Helper_ object. The iterator helper is also an `Iterator` instance, making these helper methods chainable. All iterator helper objects inherit from a common prototype object, which implements the iterator protocol:

- `next()`
  - : Calls the `next()` method of the underlying iterator, applies the helper method to the result, and returns the result.
- `return()`
  - : Calls the `return()` method of the underlying iterator, and returns the result.

The iterator helper shares the same data source as the underlying iterator, so iterating the iterator helper causes the underlying iterator to be iterated as well. There is no way to "fork" an iterator to allow it to be iterated multiple times.

```js
const it = [1, 2, 3].values();
const it2 = it.drop(0); // Essentially a copy
console.log(it.next().value); // 1
console.log(it2.next().value); // 2
console.log(it.next().value); // 3
```

### Proper iterators

There are two kinds of "iterators": objects that conform to the [iterator protocol](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) (which, at its minimum, only requires the presence of a `next()` method), and objects that inherit from the `Iterator` class, which enjoy the helper methods. They do not entail each other — objects that inherit from `Iterator` do not automatically become iterators, because the `Iterator` class does not define a `next()` method. Instead, the object needs to define a `next()` method itself. A _proper iterator_ is one that both conforms to the iterator protocol and inherits from `Iterator`, and most code expect iterators to be proper iterators and iterables to return proper iterators. To create proper iterators, define a class that extends [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator-Iterator--2ed45464a4.md), or use the [Iterator.from()](Web-JavaScript-Reference-Global_Objects-Iterator-from--2b37d12ec6.md) method.

```js
class MyIterator extends Iterator {
  next() {
    // …
  }
}

const myIterator = Iterator.from({
  next() {
    // …
  },
});
```

## Constructor

- [Iterator()](Web-JavaScript-Reference-Global_Objects-Iterator-Iterator--2ed45464a4.md)
  - : Intended to be [extended](Web-JavaScript-Reference-Classes-extends--926d1af8c5.md) by other classes that create iterators. Throws an error when constructed by itself.

## Static methods

- [Iterator.concat()](Web-JavaScript-Reference-Global_Objects-Iterator-concat--71ef5785ec.md)
  - : Creates a new `Iterator` object from a list of iterable objects. The new iterator yields the values from each of the input iterables in sequence.
- [Iterator.from()](Web-JavaScript-Reference-Global_Objects-Iterator-from--2b37d12ec6.md)
  - : Creates a new `Iterator` object from an iterator or iterable object.
- [Iterator.zip()](Web-JavaScript-Reference-Global_Objects-Iterator-zip--2385f46a0c.md)
  - : Creates a new `Iterator` object that aggregates elements from multiple iterable objects by yielding arrays containing elements at the same position.
- [Iterator.zipKeyed()](Web-JavaScript-Reference-Global_Objects-Iterator-zipKeyed--7e79121ffd.md)
  - : Creates a new `Iterator` object that aggregates elements from multiple iterable objects by yielding objects containing elements at the same position, with keys specified by the input.

## Instance properties

These properties are defined on `Iterator.prototype` and shared by all `Iterator` instances.

- [Iterator.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `Iterator` instances, the initial value is the [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator-Iterator--2ed45464a4.md) constructor.
- `Iterator.prototype[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"Iterator"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

    > [!NOTE]
    > Unlike the `[Symbol.toStringTag]` on most built-in classes, `Iterator.prototype[Symbol.toStringTag]` is writable for web compatibility reasons.

## Instance methods

- [Iterator.prototype.chunks()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/chunks) *[experimental]*
  - : Returns a new iterator helper object that splits the elements from the original iterator into consecutive array chunks. Each time the helper is iterated, it gets the specified number of elements from the underlying iterator and yields them together.
- [Iterator.prototype.drop()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/drop)
  - : Returns a new iterator helper object that skips the given number of elements at the start of this iterator.
- [Iterator.prototype.every()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/every)
  - : Returns `false` if it finds an element that does not satisfy the provided testing function. Otherwise, if the iterator is exhausted without finding such an element, it returns `true`.
- [Iterator.prototype.filter()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/filter)
  - : Returns a new iterator helper object that yields only those elements of the iterator for which the provided callback function returns `true`.
- [Iterator.prototype.find()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/find)
  - : Returns the first element produced by the iterator that satisfies the provided testing function. If no values satisfy the testing function, [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) is returned.
- [Iterator.prototype.flatMap()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/flatMap)
  - : Returns a new iterator helper object that takes each element in the original iterator, runs it through a mapping function, and yields elements returned by the mapping function (which are contained in another iterator or iterable).
- [Iterator.prototype.forEach()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/forEach)
  - : Executes a provided function once for each element produced by the iterator.
- [Iterator.prototype.includes()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/includes)
  - : Returns `true` if an element produced by the iterator is equal to the given value. Otherwise, if the iterator is exhausted without finding such an element, it returns `false`.
- [Iterator.prototype.join()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/join)
  - : Returns a string that is the concatenation of all elements produced by the iterator, separated by commas or a specified separator string.
- [Iterator.prototype.map()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/map)
  - : Returns a new iterator helper object that yields elements of the iterator, each transformed by a mapping function.
- [Iterator.prototype.reduce()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/reduce)
  - : Executes a user-supplied "reducer" callback function on each element produced by the iterator, passing in the return value from the calculation on the preceding element. The final result of running the reducer across all elements is a single value.
- [Iterator.prototype.some()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/some)
  - : Returns `true` if it finds an element that satisfies the provided testing function. Otherwise, if the iterator is exhausted without finding such an element, it returns `false`.
- [Iterator.prototype.take()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/take)
  - : Returns a new iterator helper object that yields the given number of elements in this iterator and then terminates.
- [Iterator.prototype.toArray()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/toArray)
  - : Creates a new [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) instance populated with the elements yielded from the iterator.
- [Iterator.prototype.windows()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/prototype/windows) *[experimental]*
  - : Returns a new iterator helper object that yields a sliding window of elements. Each time the helper is iterated, it yields an array removing the first element from the previous iteration and adding the next element from the original iterator.
- [`Iterator.prototype[Symbol.dispose]()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/Symbol.dispose)
  - : Calls the `return()` method of `this`, if it exists. This implements the _disposable protocol_ and allows it to be disposed when used with [using](Web-JavaScript-Reference-Statements-using--cd04f8c211.md) or [await using](Web-JavaScript-Reference-Statements-await_using--ec53c6a4c4.md).
- [`Iterator.prototype[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-Iterator-Symbol-iterator--c7a118ceb6.md)
  - : Returns the iterator object itself. This allows iterator objects to also be iterable.

## Examples

### Using an iterator as an iterable

All built-in iterators are also iterable, so you can use them in a `for...of` loop:

```js
const arrIterator = [1, 2, 3].values();
for (const value of arrIterator) {
  console.log(value);
}
// Logs: 1, 2, 3
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator)

## See also

- [Polyfill of `Iterator` in `core-js`](https://github.com/zloirock/core-js#iterator-helpers)
- [es-shims polyfill of `Iterator` and associated helpers](https://www.npmjs.com/package/es-iterator-helpers)
- [function*](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md)
- [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)
