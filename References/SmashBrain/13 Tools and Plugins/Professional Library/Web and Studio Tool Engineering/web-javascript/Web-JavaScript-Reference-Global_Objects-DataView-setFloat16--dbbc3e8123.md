---
title: MDN — DataView.prototype.setFloat16()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DataView/setFloat16
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 00da55123f681eb580d67c5e3df2ff0c1ee92453d7da01a229a41d5367500cc3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 167
---

# MDN — DataView.prototype.setFloat16()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Endianness](../glossary/Glossary-Endianness--2430a10c49.md) · [JavaScript typed arrays](Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) · [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [DataView](Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) · [Float16Array](Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DataView/setFloat16) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/dataview/setfloat16/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/dataview/setfloat16/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.DataView.setFloat16`

## Reference text

The **`setFloat16()`** method of [DataView](Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) instances takes a number and stores it as a 16-bit floating point number in the 2 bytes starting at the specified byte offset of this `DataView`. There is no alignment constraint; multi-byte values may be stored at any offset within bounds.

[MDN InteractiveExample — JavaScript Demo: DataView.prototype.setFloat16()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DataView/setFloat16)

```js interactive-example
// Create an ArrayBuffer with a size in bytes
const buffer = new ArrayBuffer(16);

const view = new DataView(buffer);
view.setFloat16(1, Math.PI);

console.log(view.getFloat16(1));
// Expected output: 3.140625
```

## Syntax

```js-nolint
setFloat16(byteOffset, value)
setFloat16(byteOffset, value, littleEndian)
```

### Parameters

- `byteOffset`
  - : The offset, in bytes, from the start of the view to store the data in.
- `value`
  - : The value to set. For how the value is encoded in bytes, see [Value encoding and normalization](Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md).
- `littleEndian` *[optional]*
  - : Indicates whether the data is stored in [little- or big-endian](../glossary/Glossary-Endianness--2430a10c49.md) format. If `false` or `undefined`, a big-endian value is written.

### Return value

[undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

### Exceptions

- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if the `byteOffset` is set such that it would store beyond the end of the view.

## Examples

### Using setFloat16()

```js
const buffer = new ArrayBuffer(10);
const dataview = new DataView(buffer);
dataview.setFloat16(0, 3);
dataview.getFloat16(1); // 0
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DataView/setFloat16)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DataView/setFloat16)

## See also

- [Polyfill of `DataView.prototype.setFloat16` in `core-js`](https://github.com/zloirock/core-js#float16-methods)
- [JavaScript typed arrays](Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) guide
- [DataView](Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md)
- [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)
- [Float16Array](Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md)
