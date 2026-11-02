---
title: MDN — Atomics.exchange()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Atomics/exchange
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a3a280b7d921afc74304143f1ee98fc8a77f2c9fbb7aa04e562b8644880a150c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 150
---

# MDN — Atomics.exchange()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Atomics](Web-JavaScript-Reference-Global_Objects-Atomics--7022c380af.md) · [Atomics.compareExchange()](Web-JavaScript-Reference-Global_Objects-Atomics-compareExchange--eecd5057f0.md) · [Atomics.store()](Web-JavaScript-Reference-Global_Objects-Atomics-store--e23827f939.md) · [BigInt64Array](Web-JavaScript-Reference-Global_Objects-BigInt64Array--9ec3bb5341.md) · [BigUint64Array](Web-JavaScript-Reference-Global_Objects-BigUint64Array--431e0aa135.md) · [Int16Array](Web-JavaScript-Reference-Global_Objects-Int16Array--2e092104fb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Atomics/exchange) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/atomics/exchange/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/atomics/exchange/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Atomics.exchange`

## Reference text

The **`Atomics.exchange()`** static method exchanges a given value at a given position in the array, and returns the old value at that position. This atomic operation guarantees that no other write happens between the read of the old value and the write of the new value.

## Syntax

```js-nolint
Atomics.exchange(typedArray, index, value)
```

### Parameters

- `typedArray`
  - : An integer typed array. One of [Int8Array](Web-JavaScript-Reference-Global_Objects-Int8Array--874ad0c71b.md), [Uint8Array](Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md), [Int16Array](Web-JavaScript-Reference-Global_Objects-Int16Array--2e092104fb.md), [Uint16Array](Web-JavaScript-Reference-Global_Objects-Uint16Array--91ed7bd7ae.md), [Int32Array](Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md), [Uint32Array](Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md), [BigInt64Array](Web-JavaScript-Reference-Global_Objects-BigInt64Array--9ec3bb5341.md), or [BigUint64Array](Web-JavaScript-Reference-Global_Objects-BigUint64Array--431e0aa135.md).
- `index`
  - : The position in the `typedArray` to exchange a `value`.
- `value`
  - : The number to exchange.

### Return value

The old value at the given position (`typedArray[index]`).

### Exceptions

- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if `typedArray` is not one of the allowed integer types.
- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if `index` is out of bounds in the `typedArray`.

## Examples

Note that these examples cannot be run directly from the console or an arbitrary web page, because `SharedArrayBuffer` is not defined unless its [security requirements](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md) are met.

### Using Atomics.exchange()

```js
// Create a SharedArrayBuffer with a size in bytes
const sab = new SharedArrayBuffer(1024);
// Create a view and set the value of the 0 index
const ta = new Uint8Array(sab);
ta[0] = 7;

console.log(Atomics.exchange(ta, 0, 12)); // 7, the old value
console.log(Atomics.load(ta, 0)); // 12, the new/current value
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Atomics/exchange)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Atomics/exchange)

## See also

- [Atomics](Web-JavaScript-Reference-Global_Objects-Atomics--7022c380af.md)
- [Atomics.compareExchange()](Web-JavaScript-Reference-Global_Objects-Atomics-compareExchange--eecd5057f0.md)
- [Atomics.store()](Web-JavaScript-Reference-Global_Objects-Atomics-store--e23827f939.md)
