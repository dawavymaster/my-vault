---
title: MDN — Atomics.or()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Atomics/or
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3e3a53ed5b82a36be0545cb4e37f5b54ee97edfa9ebbb7eb95a3ef830bf896c6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 206
---

# MDN — Atomics.or()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Atomics](Web-JavaScript-Reference-Global_Objects-Atomics--7022c380af.md) · [Atomics.and()](Web-JavaScript-Reference-Global_Objects-Atomics-and--cd91c05ef4.md) · [Atomics.xor()](Web-JavaScript-Reference-Global_Objects-Atomics-xor--aeb8dc7fde.md) · [BigInt64Array](Web-JavaScript-Reference-Global_Objects-BigInt64Array--9ec3bb5341.md) · [BigUint64Array](Web-JavaScript-Reference-Global_Objects-BigUint64Array--431e0aa135.md) · [Int16Array](Web-JavaScript-Reference-Global_Objects-Int16Array--2e092104fb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Atomics/or) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/atomics/or/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/atomics/or/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Atomics.or`

## Reference text

The **`Atomics.or()`** static method computes a bitwise OR with a given value at a given position in the array, and returns the old value at that position. This atomic operation guarantees that no other write happens until the modified value is written back.

## Syntax

```js-nolint
Atomics.or(typedArray, index, value)
```

### Parameters

- `typedArray`
  - : An integer typed array. One of [Int8Array](Web-JavaScript-Reference-Global_Objects-Int8Array--874ad0c71b.md), [Uint8Array](Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md), [Int16Array](Web-JavaScript-Reference-Global_Objects-Int16Array--2e092104fb.md), [Uint16Array](Web-JavaScript-Reference-Global_Objects-Uint16Array--91ed7bd7ae.md), [Int32Array](Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md), [Uint32Array](Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md), [BigInt64Array](Web-JavaScript-Reference-Global_Objects-BigInt64Array--9ec3bb5341.md), or [BigUint64Array](Web-JavaScript-Reference-Global_Objects-BigUint64Array--431e0aa135.md).
- `index`
  - : The position in the `typedArray` to compute the bitwise OR.
- `value`
  - : The number to compute the bitwise OR with.

### Return value

The old value at the given position (`typedArray[index]`).

### Exceptions

- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if `typedArray` is not one of the allowed integer types.
- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if `index` is out of bounds in the `typedArray`.

## Description

The bitwise OR operation yields 1, if either `a` or `b` is 1. The truth table for the OR operation is:

| `a` | `b` | `a \| b` |
| --- | --- | -------- |
| 0   | 0   | 0        |
| 0   | 1   | 1        |
| 1   | 0   | 1        |
| 1   | 1   | 1        |

For example, a bitwise OR of `5 | 1` results in `0101` which is 5 in decimal.

```plain
5  0101
1  0001
   ----
5  0101
```

## Examples

Note that these examples cannot be run directly from the console or an arbitrary web page, because `SharedArrayBuffer` is not defined unless its [security requirements](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md) are met.

### Using Atomics.or()

```js
// Create a SharedArrayBuffer with a size in bytes
const sab = new SharedArrayBuffer(1024);
// Create a view and set the value of the 0 index
const ta = new Uint8Array(sab);
ta[0] = 7;

// 7 (0111) OR 10 (1010) = 15 (1111)
console.log(Atomics.or(ta, 0, 10)); // 7, the old value
console.log(Atomics.load(ta, 0)); // 15, the new/current value
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Atomics/or)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Atomics/or)

## See also

- [Atomics](Web-JavaScript-Reference-Global_Objects-Atomics--7022c380af.md)
- [Atomics.and()](Web-JavaScript-Reference-Global_Objects-Atomics-and--cd91c05ef4.md)
- [Atomics.xor()](Web-JavaScript-Reference-Global_Objects-Atomics-xor--aeb8dc7fde.md)
