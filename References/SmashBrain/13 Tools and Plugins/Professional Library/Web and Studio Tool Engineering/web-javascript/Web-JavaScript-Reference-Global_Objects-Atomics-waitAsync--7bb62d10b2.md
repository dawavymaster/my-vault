---
title: MDN — Atomics.waitAsync()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Atomics/waitAsync
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 102bcd8210d204da3301d5a8ea406e789bb11f3b559245644052ecb48880af82
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 433
---

# MDN — Atomics.waitAsync()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Atomics](Web-JavaScript-Reference-Global_Objects-Atomics--7022c380af.md) · [Atomics.notify()](Web-JavaScript-Reference-Global_Objects-Atomics-notify--f08b3b00bc.md) · [Atomics.wait()](Web-JavaScript-Reference-Global_Objects-Atomics-wait--3a027af75a.md) · [BigInt64Array](Web-JavaScript-Reference-Global_Objects-BigInt64Array--9ec3bb5341.md) · [Int32Array](Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md) · [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Atomics/waitAsync) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/atomics/waitasync/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/atomics/waitasync/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Atomics.waitAsync`

## Reference text

The **`Atomics.waitAsync()`** static method verifies that a shared memory location contains a given value, immediately returning an object with the `value` property containing the string `"not-equal"` if the memory location does not match the given value, or `"timed-out"` if the timeout was set to zero. Otherwise the method returns an object where the `value` property is a [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with either `"ok"` when [Atomics.notify()](Web-JavaScript-Reference-Global_Objects-Atomics-notify--f08b3b00bc.md) is called, or `"timed-out"` if the timeout expires.

`Atomics.waitAsync()` and [Atomics.notify()](Web-JavaScript-Reference-Global_Objects-Atomics-notify--f08b3b00bc.md) are used together to enable thread synchronization based on a value in shared memory. A thread can proceed immediately if the synchronization value has changed, or it can wait for notification from another thread when it reaches the synchronization point.

This method only works with an [Int32Array](Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md) or [BigInt64Array](Web-JavaScript-Reference-Global_Objects-BigInt64Array--9ec3bb5341.md) that views a [SharedArrayBuffer](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md). It is non-blocking and, unlike [Atomics.wait()](Web-JavaScript-Reference-Global_Objects-Atomics-wait--3a027af75a.md), can be used on the main thread. Because it does not block the whole thread, you still need to be careful not to access the shared memory before the promise settles.

## Syntax

```js-nolint
Atomics.waitAsync(typedArray, index, value)
Atomics.waitAsync(typedArray, index, value, timeout)
```

### Parameters

- `typedArray`
  - : An [Int32Array](Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md) or [BigInt64Array](Web-JavaScript-Reference-Global_Objects-BigInt64Array--9ec3bb5341.md) that views a [SharedArrayBuffer](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md).
- `index`
  - : The position in the `typedArray` to wait on.
- `value`
  - : The expected value to test.
- `timeout` *[optional]*
  - : Time to wait in milliseconds. [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) (and values that get converted to `NaN`, such as `undefined`) becomes [Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity). Negative values become `0`.

### Return value

An [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) with the following properties:

- `async`
  - : A boolean indicating whether the `value` property is a [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) or not.
- `value`
  - : If `async` is `false`, it will be a string which is either `"not-equal"` or `"timed-out"` (only when the `timeout` parameter is `0`). If `async` is `true`, it will be a [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which is fulfilled with a string value, either `"ok"` or `"timed-out"`. The promise is never rejected.

### Exceptions

- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if `typedArray` is not an [Int32Array](Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md) or [BigInt64Array](Web-JavaScript-Reference-Global_Objects-BigInt64Array--9ec3bb5341.md) that views a [SharedArrayBuffer](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md).
- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if `index` is out of bounds in the `typedArray`.

## Examples

Note that these examples cannot be run directly from the console or an arbitrary web page, because `SharedArrayBuffer` is not defined unless its [security requirements](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md) are met.

### Using Atomics.waitAsync()

Given a shared `Int32Array`:

```js
// Create a SharedArrayBuffer with a size in bytes
const sab = new SharedArrayBuffer(1024);
const int32 = new Int32Array(sab);
```

A reading thread is sleeping and waiting on location 0 which is expected to be 0.
The `result.value` will be a promise.

```js
const result = Atomics.waitAsync(int32, 0, 0, 1000);
// { async: true, value: Promise {<pending>} }
```

In the reading thread or in another thread, the memory location 0 is called and the promise can be resolved with `"ok"`.

```js
Atomics.notify(int32, 0);
// { async: true, value: Promise {<fulfilled>: 'ok'} }
```

If it isn't resolving to `"ok"`, the value in the shared memory location wasn't the expected (the `value` would be `"not-equal"` instead of a promise) or the timeout was reached (the promise will resolve to `"time-out"`).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Atomics/waitAsync)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Atomics/waitAsync)

## See also

- [Atomics](Web-JavaScript-Reference-Global_Objects-Atomics--7022c380af.md)
- [Atomics.wait()](Web-JavaScript-Reference-Global_Objects-Atomics-wait--3a027af75a.md)
- [Atomics.notify()](Web-JavaScript-Reference-Global_Objects-Atomics-notify--f08b3b00bc.md)
