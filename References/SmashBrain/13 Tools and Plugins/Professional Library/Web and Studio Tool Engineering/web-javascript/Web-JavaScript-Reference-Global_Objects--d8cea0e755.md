---
title: MDN — Standard built-in objects
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1e27fc72af1dcccdbfc84f492454bf97c35d31cca841ce7114b0f43fb5375c4a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 359
---

# MDN — Standard built-in objects

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document Object Model (DOM)](../web-api/Web-API-Document_Object_Model--aeb1a18583.md) · [JavaScript](Web-JavaScript--814772e047.md) · [Working with objects](Web-JavaScript-Guide-Working_with_objects--5b1504f144.md) · [AbstractModuleSource](Web-JavaScript-Reference-Global_Objects-AbstractModuleSource--f02db9d968.md) · [AggregateError](Web-JavaScript-Reference-Global_Objects-AggregateError--45a7bb96d5.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

This chapter documents all of JavaScript's standard, built-in objects, including their methods and properties.

The term "global objects" (or standard built-in objects) here is not to be confused with **the global object**. Here, "global objects" refer to **objects in the global scope**.

The **global object** itself can be accessed using the [this](Web-JavaScript-Reference-Operators-this--623ce96d45.md) operator in the global scope. In fact, the global scope **consists of** the properties of the global object, including inherited properties, if any.

Other objects in the global scope are either [created by the user script](Web-JavaScript-Guide-Working_with_objects--5b1504f144.md) or provided by the host application. The host objects available in browser contexts are documented in the [API reference](https://developer.mozilla.org/en-US/docs/Web/API).

For more information about the distinction between the [DOM](../web-api/Web-API-Document_Object_Model--aeb1a18583.md) and core [JavaScript](Web-JavaScript--814772e047.md), see [JavaScript technologies overview](Web-JavaScript-Reference-JavaScript_technologies_overview--a0dc4efe24.md).

## Standard objects by category

### Value properties

These global properties return a simple value. They have no properties or methods.

- [globalThis](Web-JavaScript-Reference-Global_Objects-globalThis--54ab41be58.md)
- [Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity)
- [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md)
- [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

### Function properties

These global functions—functions which are called globally, rather than on an object—directly return their results to the caller.

- [eval()](Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md)
- [isFinite()](Web-JavaScript-Reference-Global_Objects-isFinite--c90533ec00.md)
- [isNaN()](Web-JavaScript-Reference-Global_Objects-isNaN--804b16a818.md)
- [parseFloat()](Web-JavaScript-Reference-Global_Objects-parseFloat--dd6f3e2b14.md)
- [parseInt()](Web-JavaScript-Reference-Global_Objects-parseInt--e2daf67e10.md)
- [decodeURI()](Web-JavaScript-Reference-Global_Objects-decodeURI--403a121960.md)
- [decodeURIComponent()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/decodeURIComponent)
- [encodeURI()](Web-JavaScript-Reference-Global_Objects-encodeURI--6ce8295967.md)
- [encodeURIComponent()](Web-JavaScript-Reference-Global_Objects-encodeURIComponent--7baa4d1656.md)
- [escape()](Web-JavaScript-Reference-Global_Objects-RegExp-escape--6c8a1d9282.md) *[deprecated]*
- [unescape()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/unescape) *[deprecated]*

### Fundamental objects

These objects represent fundamental language constructs.

- [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md)
- [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md)
- [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md)
- [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md)

### Error objects

Error objects are a special type of fundamental object. They include the basic [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md) type, as well as several specialized error types.

- [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md)
- [AggregateError](Web-JavaScript-Reference-Global_Objects-AggregateError--45a7bb96d5.md)
- [EvalError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/EvalError)
- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
- [ReferenceError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ReferenceError)
- [SuppressedError](Web-JavaScript-Reference-Global_Objects-SuppressedError--d066cd7b2f.md)
- [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)
- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
- [URIError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/URIError)
- [InternalError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/InternalError) [Upstream template: non-standard_inline]

### Numbers and dates

These are the base objects representing numbers, dates, and mathematical calculations.

- [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md)
- [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md)
- [Math](Web-JavaScript-Reference-Global_Objects-Math--f536c744b9.md)
- [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md)
- [Temporal](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md)

### Text processing

These objects represent strings and support manipulating them.

- [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md)
- [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md)

### Indexed collections

These objects represent collections of data which are ordered by an index value. This includes (typed) arrays and array-like constructs.

- [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)
- [TypedArray](Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)
- [Int8Array](Web-JavaScript-Reference-Global_Objects-Int8Array--874ad0c71b.md)
- [Uint8Array](Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md)
- [Uint8ClampedArray](Web-JavaScript-Reference-Global_Objects-Uint8ClampedArray--5ba07a486b.md)
- [Int16Array](Web-JavaScript-Reference-Global_Objects-Int16Array--2e092104fb.md)
- [Uint16Array](Web-JavaScript-Reference-Global_Objects-Uint16Array--91ed7bd7ae.md)
- [Int32Array](Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md)
- [Uint32Array](Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md)
- [BigInt64Array](Web-JavaScript-Reference-Global_Objects-BigInt64Array--9ec3bb5341.md)
- [BigUint64Array](Web-JavaScript-Reference-Global_Objects-BigUint64Array--431e0aa135.md)
- [Float16Array](Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md)
- [Float32Array](Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md)
- [Float64Array](Web-JavaScript-Reference-Global_Objects-Float64Array--bbeea2552d.md)

### Keyed collections

These objects represent collections which use keys. The iterable collections ([Map](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) and [Set](Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md)) contain elements which are easily iterated in the order of insertion.

- [Map](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md)
- [Set](Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md)
- [WeakMap](Web-JavaScript-Reference-Global_Objects-WeakMap--61c24d6947.md)
- [WeakSet](Web-JavaScript-Reference-Global_Objects-WeakSet--cfbdf82eb3.md)

### Structured data

These objects represent and interact with structured data buffers and data coded using JavaScript Object Notation (JSON).

- [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)
- [SharedArrayBuffer](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md)
- [DataView](Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md)
- [Atomics](Web-JavaScript-Reference-Global_Objects-Atomics--7022c380af.md)
- [JSON](Web-JavaScript-Reference-Global_Objects-JSON--75bab3eb88.md)

### Managing memory

These objects interact with the garbage collection mechanism.

- [WeakRef](Web-JavaScript-Reference-Global_Objects-WeakRef--c27d41270a.md)
- [FinalizationRegistry](Web-JavaScript-Reference-Global_Objects-FinalizationRegistry--badb93dc1c.md)

### Control abstraction objects

Control abstractions can help to structure code, especially async code (without using deeply nested callbacks, for example).

- [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md)
- [AsyncIterator](Web-JavaScript-Reference-Global_Objects-AsyncIterator--20eadd96ad.md)
- [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)
- [GeneratorFunction](Web-JavaScript-Reference-Global_Objects-GeneratorFunction--96905b3b1e.md)
- [AsyncGeneratorFunction](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction--e908316d5f.md)
- [Generator](Web-JavaScript-Reference-Global_Objects-Generator--56af488477.md)
- [AsyncGenerator](Web-JavaScript-Reference-Global_Objects-AsyncGenerator--66d3b10d86.md)
- [AsyncFunction](Web-JavaScript-Reference-Global_Objects-AsyncFunction--52b72222db.md)
- [DisposableStack](Web-JavaScript-Reference-Global_Objects-DisposableStack--65aace55e0.md)
- [AsyncDisposableStack](Web-JavaScript-Reference-Global_Objects-AsyncDisposableStack--cc0dd54993.md)

### Reflection

- [AbstractModuleSource](Web-JavaScript-Reference-Global_Objects-AbstractModuleSource--f02db9d968.md)
- [Reflect](Web-JavaScript-Reference-Global_Objects-Reflect--33e42c25f6.md)
- [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md)

### Internationalization

Additions to the ECMAScript core for language-sensitive functionalities.

- [Intl](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md)
- [Intl.Collator](Web-JavaScript-Reference-Global_Objects-Intl-Collator--318354668f.md)
- [Intl.DateTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-DateTimeFormat--5e159bf561.md)
- [Intl.DisplayNames](Web-JavaScript-Reference-Global_Objects-Intl-DisplayNames--f8b4a7e518.md)
- [Intl.DurationFormat](Web-JavaScript-Reference-Global_Objects-Intl-DurationFormat--97542aa8f3.md)
- [Intl.ListFormat](Web-JavaScript-Reference-Global_Objects-Intl-ListFormat--8d0316a53c.md)
- [Intl.Locale](Web-JavaScript-Reference-Global_Objects-Intl-Locale--c10446662b.md)
- [Intl.NumberFormat](Web-JavaScript-Reference-Global_Objects-Intl-NumberFormat--d2a85fbc19.md)
- [Intl.PluralRules](Web-JavaScript-Reference-Global_Objects-Intl-PluralRules--454e54e272.md)
- [Intl.RelativeTimeFormat](Web-JavaScript-Reference-Global_Objects-Intl-RelativeTimeFormat--d31d02b385.md)
- [Intl.Segmenter](Web-JavaScript-Reference-Global_Objects-Intl-Segmenter--5e8a507756.md)
