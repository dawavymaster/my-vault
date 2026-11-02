---
title: MDN — TypedArray.of()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray/of
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e94d15b7cde795d7e4196ac342eb29dd66c4860ee71157743730c080c6d90dcd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 164
---

# MDN — TypedArray.of()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript typed arrays](Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Array.of()](Web-JavaScript-Reference-Global_Objects-Array-of--06e7c1ddb7.md) · [BigInt64Array](Web-JavaScript-Reference-Global_Objects-BigInt64Array--9ec3bb5341.md) · [BigUint64Array](Web-JavaScript-Reference-Global_Objects-BigUint64Array--431e0aa135.md) · [Float16Array](Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray/of) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/typedarray/of/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/typedarray/of/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.TypedArray.of`

## Reference text

The **`TypedArray.of()`** static method creates a new
[typed array](Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md) from a variable number of arguments. This method is nearly the same as
[Array.of()](Web-JavaScript-Reference-Global_Objects-Array-of--06e7c1ddb7.md).

[MDN InteractiveExample — JavaScript Demo: TypedArray.of()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray/of)

```js interactive-example
const int16array = Int16Array.of("10", "20", "30", "40", "50");

console.log(int16array);
// Expected output: Int16Array [10, 20, 30, 40, 50]
```

## Syntax

```js-nolint
TypedArray.of()
TypedArray.of(element1)
TypedArray.of(element1, element2)
TypedArray.of(element1, element2, /* …, */ elementN)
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

- `element1`, …, `elementN`
  - : Elements used to create the typed array.

### Return value

A new [TypedArray](Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md) instance.

## Description

See [Array.of()](Web-JavaScript-Reference-Global_Objects-Array-of--06e7c1ddb7.md) for more details. There are some subtle distinctions between [Array.of()](Web-JavaScript-Reference-Global_Objects-Array-of--06e7c1ddb7.md) and
`TypedArray.of()`:

- If the `this` value passed to `TypedArray.of()` is not a constructor, `TypedArray.of()` will throw a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md), while `Array.of()` defaults to creating a new [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md).
- `TypedArray.of()` uses `[[Set]]` while `Array.of()` uses `[[DefineOwnProperty]]`. Hence, when working with [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md) objects, it calls [`handler.set()`](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-set--56d7ce9712.md) to create new elements rather than [`handler.defineProperty()`](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-definePropert--c967505f01.md).

## Examples

### Using of()

```js
Uint8Array.of(1); // Uint8Array [ 1 ]
Int8Array.of("1", "2", "3"); // Int8Array [ 1, 2, 3 ]
Float32Array.of(1, 2, 3); // Float32Array [ 1, 2, 3 ]
Int16Array.of(undefined); // Int16Array [ 0 ]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray/of)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray/of)

## See also

- [Polyfill of `TypedArray.of` in `core-js`](https://github.com/zloirock/core-js#ecmascript-typed-arrays)
- [JavaScript typed arrays](Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) guide
- [TypedArray](Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)
- [TypedArray.from()](Web-JavaScript-Reference-Global_Objects-TypedArray-from--3efef3b4dc.md)
- [Array.of()](Web-JavaScript-Reference-Global_Objects-Array-of--06e7c1ddb7.md)
