---
title: 'MDN — RangeError: invalid array length'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Invalid_array_length
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a6415fbd17b85c999383379fe3ff0bbc614674ff46bf883facdd32b1bda36e88
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 294
---

# MDN — RangeError: invalid array length

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Array.prototype.concat()](Web-JavaScript-Reference-Global_Objects-Array-concat--7933a4282e.md) · [Array: length](Web-JavaScript-Reference-Global_Objects-Array-length--815f183519.md) · [Array.prototype.push()](Web-JavaScript-Reference-Global_Objects-Array-push--181dea4de6.md) · [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Invalid_array_length) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/invalid_array_length/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/invalid_array_length/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "Invalid array length" occurs when specifying an array length that is either negative, a floating number or exceeds the maximum supported by the platform (i.e., when creating an [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) or [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), or when setting the [length](Web-JavaScript-Reference-Global_Objects-Array-length--815f183519.md) property).

The maximum allowed array length depends on the platform, browser and browser version.
For [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) the maximum length is 2<sup>32</sup>-1.
For [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) the maximum is 2<sup>31</sup>-1 (2GiB-1) on 32-bit systems.
From Firefox version 89 the maximum value of [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) is 2<sup>33</sup> (8GiB) on 64-bit systems.

> [!NOTE]
> `Array` and `ArrayBuffer` are independent data structures (the implementation of one does not affect the other).

## Message

```plain
RangeError: invalid array length (V8-based & Firefox)
RangeError: Array size is not a small enough positive integer. (Safari)

RangeError: Invalid array buffer length (V8-based)
RangeError: length too large (Safari)
```

## Error type

[RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)

## What went wrong?

The error might appear when attempting to produce an [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) or [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) with an invalid length, which includes:

- Negative length, via the constructor or setting the [length](Web-JavaScript-Reference-Global_Objects-Array-length--815f183519.md) property.
- Non-integer length, via the constructor or setting the [length](Web-JavaScript-Reference-Global_Objects-Array-length--815f183519.md) property. (The `ArrayBuffer` constructor coerces the length to an integer, but the `Array` constructor does not.)
- Exceeding the maximum length supported by the platform. For arrays, the maximum length is 2<sup>32</sup>-1. For `ArrayBuffer`, the maximum length is 2<sup>31</sup>-1 (2GiB-1) on 32-bit systems, or 2<sup>33</sup> (8GiB) on 64-bit systems. This can happen via the constructor, setting the `length` property, or array methods that implicitly set the length property (such as [push](Web-JavaScript-Reference-Global_Objects-Array-push--181dea4de6.md) and [concat](Web-JavaScript-Reference-Global_Objects-Array-concat--7933a4282e.md)).

If you are creating an `Array` using the constructor, you probably want to use the literal notation instead, as the first argument is interpreted as the length of the `Array`. Otherwise, you might want to clamp the length before setting the length property, or using it as an argument of the constructor.

## Examples

### Invalid cases

```js example-bad
new Array(2 ** 40);
new Array(-1);
new ArrayBuffer(2 ** 32); // 32-bit system
new ArrayBuffer(-1);

const a = [];
a.length -= 1; // set the length property to -1

const b = new Array(2 ** 32 - 1);
b.length += 1; // set the length property to 2^32
b.length = 2.5; // set the length property to a floating-point number

const c = new Array(2.5); // pass a floating-point number

// Concurrent modification that accidentally grows the array infinitely
const arr = [1, 2, 3];
for (const e of arr) {
  arr.push(e * 10);
}
```

### Valid cases

```js example-good
[2 ** 40]; // [ 1099511627776 ]
[-1]; // [ -1 ]
new ArrayBuffer(2 ** 31 - 1);
new ArrayBuffer(2 ** 33); // 64-bit systems after Firefox 89
new ArrayBuffer(0);

const a = [];
a.length = Math.max(0, a.length - 1);

const b = new Array(2 ** 32 - 1);
b.length = Math.min(0xffffffff, b.length + 1);
// 0xffffffff is the hexadecimal notation for 2^32 - 1
// which can also be written as (-1 >>> 0)

b.length = 3;

const c = new Array(3);

// Because array methods save the length before iterating, it is safe to grow
// the array during iteration
const arr = [1, 2, 3];
arr.forEach((e) => arr.push(e * 10));
```

## See also

- [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)
- [length](Web-JavaScript-Reference-Global_Objects-Array-length--815f183519.md)
- [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)
