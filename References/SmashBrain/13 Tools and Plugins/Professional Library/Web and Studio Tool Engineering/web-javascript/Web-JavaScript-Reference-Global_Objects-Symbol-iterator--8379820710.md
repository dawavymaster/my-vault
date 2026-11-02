---
title: MDN — Symbol.iterator
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/iterator
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f3f8d2785ee73f450dfbba828358b654c35b4347767b34b693ce59317383a0cb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 416
---

# MDN — Symbol.iterator

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [argumentsSymbol.iterator()](Web-JavaScript-Reference-Functions-arguments-Symbol-iterator--28bd05b338.md) · [Array.prototypeSymbol.iterator()](Web-JavaScript-Reference-Global_Objects-Array-Symbol-iterator--49397bd8e0.md) · [Segments.prototypeSymbol.iterator()](Web-JavaScript-Reference-Global_Objects-Intl-Segmenter-segment-Se--682c935a96.md) · [Map.prototypeSymbol.iterator()](Web-JavaScript-Reference-Global_Objects-Map-Symbol-iterator--8a866d24f6.md) · [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) · [Set.prototypeSymbol.iterator()](Web-JavaScript-Reference-Global_Objects-Set-Symbol-iterator--e31eb06c25.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/iterator) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/symbol/iterator/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/symbol/iterator/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-data-property`
- browser-compat: `javascript.builtins.Symbol.iterator`

## Reference text

The **`Symbol.iterator`** static data property represents the [well-known symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md) `Symbol.iterator`. The [iterable protocol](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) looks up this symbol for the method that returns the iterator for an object. In order for an object to be iterable, it must have a `[Symbol.iterator]` key.

[MDN InteractiveExample — JavaScript Demo: Symbol.iterator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/iterator)

```js interactive-example
const iterable = {};

iterable[Symbol.iterator] = function* () {
  yield 1;
  yield 2;
  yield 3;
};

console.log([...iterable]);
// Expected output: Array [1, 2, 3]
```

## Value

The well-known symbol `Symbol.iterator`.

[MDN js_property_attributes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/iterator)

## Description

Whenever an object needs to be iterated (such as at the beginning of a `for...of` loop), its `[Symbol.iterator]()` method is called with no arguments, and the returned **iterator** is used to obtain the values to be iterated.

Some built-in types have a default iteration behavior, while other types (such as [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md)) do not. Some built-in types with a `[Symbol.iterator]()` method are:

- [`Array.prototype[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-Array-Symbol-iterator--49397bd8e0.md)
- [`TypedArray.prototype[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-TypedArray-Symbol-iterato--d1461a3586.md)
- [`String.prototype[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-String-Symbol-iterator--e2b207dd15.md)
- [`Map.prototype[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-Map-Symbol-iterator--8a866d24f6.md)
- [`Set.prototype[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-Set-Symbol-iterator--e31eb06c25.md)

See also [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) for more information.

## Examples

### User-defined iterables

We can make our own iterables like this:

```js
const myIterable = {};
myIterable[Symbol.iterator] = function* () {
  yield 1;
  yield 2;
  yield 3;
};
[...myIterable]; // [1, 2, 3]
```

Or iterables can be defined directly inside a class or object using a [computed property](Web-JavaScript-Reference-Operators-Object_initializer--64604bd359.md):

```js
class Foo {
  *[Symbol.iterator]() {
    yield 1;
    yield 2;
    yield 3;
  }
}

const someObj = {
  *[Symbol.iterator]() {
    yield "a";
    yield "b";
  },
};

console.log(...new Foo()); // 1, 2, 3
console.log(...someObj); // 'a', 'b'
```

### Non-well-formed iterables

If an iterable's `[Symbol.iterator]()` method does not return an iterator object, then it is a non-well-formed iterable. Using it as such is likely to result in runtime exceptions or buggy behavior:

```js example-bad
const nonWellFormedIterable = {};
nonWellFormedIterable[Symbol.iterator] = () => 1;
[...nonWellFormedIterable]; // TypeError: [Symbol.iterator]() returned a non-object value
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/iterator)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/iterator)

## See also

- [Polyfill of `Symbol.iterator` in `core-js`](https://github.com/zloirock/core-js#ecmascript-symbol)
- [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)
- [`Array.prototype[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-Array-Symbol-iterator--49397bd8e0.md)
- [`TypedArray.prototype[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-TypedArray-Symbol-iterato--d1461a3586.md)
- [`String.prototype[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-String-Symbol-iterator--e2b207dd15.md)
- [`Map.prototype[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-Map-Symbol-iterator--8a866d24f6.md)
- [`Set.prototype[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-Set-Symbol-iterator--e31eb06c25.md)
- [`arguments[Symbol.iterator]()`](Web-JavaScript-Reference-Functions-arguments-Symbol-iterator--28bd05b338.md)
- [`Segments.prototype[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-Intl-Segmenter-segment-Se--682c935a96.md)
