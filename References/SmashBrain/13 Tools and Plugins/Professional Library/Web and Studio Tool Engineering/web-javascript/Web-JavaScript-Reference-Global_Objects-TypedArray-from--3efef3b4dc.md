---
title: MDN — TypedArray.from()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray/from
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3662e3257d3d40bbce5747b6f8e0d10800a7f274dbc309c16865a6d172a26687
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 420
---

# MDN — TypedArray.from()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript typed arrays](Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Array.from()](Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md) · [BigInt64Array](Web-JavaScript-Reference-Global_Objects-BigInt64Array--9ec3bb5341.md) · [BigUint64Array](Web-JavaScript-Reference-Global_Objects-BigUint64Array--431e0aa135.md) · [Float16Array](Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray/from) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/typedarray/from/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/typedarray/from/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.TypedArray.from`

## Reference text

The **`TypedArray.from()`** static method creates a new
[typed array](Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)
from an array-like or iterable object. This method is nearly the same as
[Array.from()](Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md).

[MDN InteractiveExample — JavaScript Demo: TypedArray.from()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray/from)

```js interactive-example
const uint16 = Int16Array.from("12345");

console.log(uint16);
// Expected output: Int16Array [1, 2, 3, 4, 5]
```

## Syntax

```js-nolint
TypedArray.from(arrayLike, mapFn)
TypedArray.from(arrayLike, mapFn, thisArg)
```

Where `TypedArray` is one of:

- [Int8Array](Web-JavaScript-Reference-Global_Objects-Int8Array--874ad0c71b.md)
- [Uint8Array](Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md)
- [Uint8ClampedArray](Web-JavaScript-Reference-Global_Objects-Uint8ClampedArray--5ba07a486b.md)
- [Int16Array](Web-JavaScript-Reference-Global_Objects-Int16Array--2e092104fb.md)
- [Uint16Array](Web-JavaScript-Reference-Global_Objects-Uint16Array--91ed7bd7ae.md)
- [Int32Array](Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md)
- [Uint32Array](Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md)
- [Float16Array](Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md)
- [Float32Array](Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md)
- [Float64Array](Web-JavaScript-Reference-Global_Objects-Float64Array--bbeea2552d.md)
- [BigInt64Array](Web-JavaScript-Reference-Global_Objects-BigInt64Array--9ec3bb5341.md)
- [BigUint64Array](Web-JavaScript-Reference-Global_Objects-BigUint64Array--431e0aa135.md)

### Parameters

- `arrayLike`
  - : An iterable or array-like object to convert to a typed array.
- `mapFn` *[optional]*
  - : A function to call on every element of the typed array. If provided, every value to be added to the array is first passed through this function, and `mapFn`'s return value is added to the typed array instead. The function is called with the following arguments:
    - `element`
      - : The current element being processed in the typed array.
    - `index`
      - : The index of the current element being processed in the typed array.
- `thisArg` *[optional]*
  - : Value to use as `this` when executing `mapFn`.

### Return value

A new [TypedArray](Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md) instance.

## Description

See [Array.from()](Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md) for more details.

There are some subtle distinctions between [Array.from()](Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md) and `TypedArray.from()` (note: the `this` value mentioned below is the `this` value that `TypedArray.from()` was called with, not the `thisArg` argument used to invoke `mapFn`):

- If the `this` value of `TypedArray.from()` is not a constructor, `TypedArray.from()` will throw a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md), while `Array.from()` defaults to creating a new [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md).
- The object constructed by `this` must be a `TypedArray` instance, while `Array.from()` allows its `this` value to be constructed to any object.
- When the `source` parameter is an iterator, `TypedArray.from()` first collects all the values from the iterator, then creates an instance of `this` using the count, and finally sets the values on the instance. `Array.from()` sets each value as it receives them from the iterator, then sets its `length` at the end.
- `TypedArray.from()` uses `[[Set]]` while `Array.from()` uses `[[DefineOwnProperty]]`. Hence, when working with [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md) objects, it calls [`handler.set()`](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-set--56d7ce9712.md) to create new elements rather than [`handler.defineProperty()`](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-definePropert--c967505f01.md).
- When `Array.from()` gets an array-like which isn't an iterator, it respects holes. `TypedArray.from()` will ensure the result is dense.

## Examples

### From an iterable object (Set)

```js
const s = new Set([1, 2, 3]);
Uint8Array.from(s);
// Uint8Array [ 1, 2, 3 ]
```

### From a string

```js
Int16Array.from("123");
// Int16Array [ 1, 2, 3 ]
```

### Use with arrow function and map

Using an arrow function as the map function to manipulate the elements

```js
Float32Array.from([1, 2, 3], (x) => x + x);
// Float32Array [ 2, 4, 6 ]
```

### Generate a sequence of numbers

```js
Uint8Array.from({ length: 5 }, (v, k) => k);
// Uint8Array [ 0, 1, 2, 3, 4 ]
```

### Calling from() on non-TypedArray constructors

The `this` value of `from()` must be a constructor that returns a `TypedArray` instance.

```js
function NotArray(len) {
  console.log("NotArray called with length", len);
}

Int8Array.from.call({}, []); // TypeError: #<Object> is not a constructor
Int8Array.from.call(NotArray, []);
// NotArray called with length 0
// TypeError: Method %TypedArray%.from called on incompatible receiver #<NotArray>
```

```js
function NotArray2(len) {
  console.log("NotArray2 called with length", len);
  return new Uint8Array(len);
}
console.log(Int8Array.from.call(NotArray2, [1, 2, 3]));
// NotArray2 called with length 3
// Uint8Array(3) [ 1, 2, 3 ]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray/from)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray/from)

## See also

- [Polyfill of `TypedArray.from` in `core-js`](https://github.com/zloirock/core-js#ecmascript-typed-arrays)
- [JavaScript typed arrays](Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) guide
- [TypedArray](Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)
- [TypedArray.of()](Web-JavaScript-Reference-Global_Objects-TypedArray-of--bfe5bce0a9.md)
- [TypedArray.prototype.map()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray/prototype/map)
- [Array.from()](Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md)
