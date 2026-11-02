---
title: MDN — Float16Array
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Float16Array
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e619f386f5ee87b0e27fa92c28f685fb93e83d375c5a9086ce1a43919123b6cd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 250
---

# MDN — Float16Array

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript typed arrays](Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) · [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [DataView](Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) · [Object.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md) · [TypedArray](Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Float16Array) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/float16array/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/float16array/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.Float16Array`

## Reference text

The **`Float16Array`** typed array represents an array of 16-bit floating point numbers in the platform byte order. If control over byte order is needed, use [DataView](Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) instead. The contents are initialized to `0` unless initialization data is explicitly provided. Once established, you can reference elements in the array using the object's methods, or using standard array index syntax (that is, using bracket notation).

`Float16Array` is a subclass of the hidden [TypedArray](Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md) class.

> [!NOTE]
> Float16 support is not universal, both in the JavaScript API and the underlying CPU architecture. Using it may result in slower performance on some platforms. It is intended for interacting with highly optimized and performance-sensitive systems such as [float-backed canvases](https://github.com/w3c/ColorWeb-CG/blob/main/canvas_float.md), WebGPU, WebGL, and deep learning models including [stable diffusion](https://github.com/huggingface/blog/blob/main/stable_diffusion.md).

## Constructor

- [Float16Array()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Float16Array/Float16Array)
  - : Creates a new `Float16Array` object.

## Static properties

_Also inherits static properties from its parent [TypedArray](Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)_.

- [Float16Array.BYTES_PER_ELEMENT](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray/BYTES_PER_ELEMENT)
  - : Returns a number value of the element size. `2` in the case of `Float16Array`.

## Static methods

_Inherits static methods from its parent [TypedArray](Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)_.

## Instance properties

_Also inherits instance properties from its parent [TypedArray](Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)_.

These properties are defined on `Float16Array.prototype` and shared by all `Float16Array` instances.

- [Float16Array.prototype.BYTES_PER_ELEMENT](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray/BYTES_PER_ELEMENT)
  - : Returns a number value of the element size. `2` in the case of a `Float16Array`.
- [Float16Array.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `Float16Array` instances, the initial value is the [Float16Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Float16Array/Float16Array) constructor.

## Instance methods

_Inherits instance methods from its parent [TypedArray](Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)_.

## Examples

### Different ways to create a Float16Array

```js
// From a length
const float16 = new Float16Array(2);
float16[0] = 42;
console.log(float16[0]); // 42
console.log(float16.length); // 2
console.log(float16.BYTES_PER_ELEMENT); // 2

// From an array
const x = new Float16Array([21, 31]);
console.log(x[1]); // 31

// From another TypedArray
const y = new Float16Array(x);
console.log(y[0]); // 21

// From an ArrayBuffer
const buffer = new ArrayBuffer(32);
const z = new Float16Array(buffer, 4, 4);
console.log(z.byteOffset); // 4

// From an iterable
const iterable = (function* () {
  yield* [1, 2, 3];
})();
const float16FromIterable = new Float16Array(iterable);
console.log(float16FromIterable);
// Float16Array [1, 2, 3]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Float16Array)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Float16Array)

## See also

- [JavaScript typed arrays](Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) guide
- [TypedArray](Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)
- [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)
- [DataView](Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md)
