---
title: MDN — DataView.prototype.setBigInt64()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DataView/setBigInt64
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4df9b4d6e86277f11ee42c172a6e6387cc712fa017a754919e6f15f9455e6106
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 160
---

# MDN — DataView.prototype.setBigInt64()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Endianness](../glossary/Glossary-Endianness--2430a10c49.md) · [JavaScript typed arrays](Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) · [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [BigInt64Array](Web-JavaScript-Reference-Global_Objects-BigInt64Array--9ec3bb5341.md) · [DataView](Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DataView/setBigInt64) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/dataview/setbigint64/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/dataview/setbigint64/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.DataView.setBigInt64`

## Reference text

The **`setBigInt64()`** method of [DataView](Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) instances takes a BigInt and stores it as a 64-bit signed integer in the 8 bytes starting at the specified byte offset of this `DataView`. There is no alignment constraint; multi-byte values may be stored at any offset within bounds.

[MDN InteractiveExample — JavaScript Demo: DataView.prototype.setBigInt64()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DataView/setBigInt64)

```js interactive-example
// Create an ArrayBuffer with a size in bytes
const buffer = new ArrayBuffer(16);

// Highest possible BigInt value that fits in a signed 64-bit integer
const max = 2n ** (64n - 1n) - 1n;

const view = new DataView(buffer);
view.setBigInt64(1, max);

console.log(view.getBigInt64(1));
// Expected output: 9223372036854775807n
```

## Syntax

```js-nolint
setBigInt64(byteOffset, value)
setBigInt64(byteOffset, value, littleEndian)
```

### Parameters

- `byteOffset`
  - : The offset, in bytes, from the start of the view to store the data in.
- `value`
  - : The value to set as a [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md). For how the value is encoded in bytes, see [Value encoding and normalization](Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md).
- `littleEndian` *[optional]*
  - : Indicates whether the data is stored in [little- or big-endian](../glossary/Glossary-Endianness--2430a10c49.md) format. If `false` or `undefined`, a big-endian value is written.

### Return value

[undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

### Exceptions

- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if the `byteOffset` is set such that it would store beyond the end of the view.

## Examples

### Using setBigInt64()

```js
const buffer = new ArrayBuffer(10);
const dataview = new DataView(buffer);
dataview.setBigInt64(0, 3n);
dataview.getBigInt64(1); // 768n
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DataView/setBigInt64)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DataView/setBigInt64)

## See also

- [JavaScript typed arrays](Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) guide
- [DataView](Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md)
- [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)
- [BigInt64Array](Web-JavaScript-Reference-Global_Objects-BigInt64Array--9ec3bb5341.md)
