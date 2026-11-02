---
title: MDN — Atomics.wait()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Atomics/wait
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7c7a67ea29af490e0eed1b7a23eb761135dada2766906c39a923bb1fd7a91e3a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 427
---

# MDN — Atomics.wait()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Atomics](Web-JavaScript-Reference-Global_Objects-Atomics--7022c380af.md) · [Atomics.notify()](Web-JavaScript-Reference-Global_Objects-Atomics-notify--f08b3b00bc.md) · [Atomics.waitAsync()](Web-JavaScript-Reference-Global_Objects-Atomics-waitAsync--7bb62d10b2.md) · [BigInt64Array](Web-JavaScript-Reference-Global_Objects-BigInt64Array--9ec3bb5341.md) · [Int32Array](Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md) · [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Atomics/wait) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/atomics/wait/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/atomics/wait/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Atomics.wait`

## Reference text

The **`Atomics.wait()`** static method verifies that a shared memory location contains a given value and if so sleeps, awaiting a wake-up notification or a timeout. It returns a string which is `"not-equal"` if the memory location does not match the given value, `"ok"` if woken by [Atomics.notify()](Web-JavaScript-Reference-Global_Objects-Atomics-notify--f08b3b00bc.md), or `"timed-out"` if the timeout expires.

`Atomics.wait()` and [Atomics.notify()](Web-JavaScript-Reference-Global_Objects-Atomics-notify--f08b3b00bc.md) are used together to enable thread synchronization based on a value in shared memory. A thread can proceed immediately if the synchronization value has changed, or it can wait for notification from another thread when it reaches the synchronization point.

This method only works with an [Int32Array](Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md) or [BigInt64Array](Web-JavaScript-Reference-Global_Objects-BigInt64Array--9ec3bb5341.md) that views a [SharedArrayBuffer](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md). It is blocking and cannot be used in the main thread. For a non-blocking, asynchronous version of this method, see [Atomics.waitAsync()](Web-JavaScript-Reference-Global_Objects-Atomics-waitAsync--7bb62d10b2.md).

## Syntax

```js-nolint
Atomics.wait(typedArray, index, value)
Atomics.wait(typedArray, index, value, timeout)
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

A string which is either `"not-equal"`, `"ok"`, or `"timed-out"`.

- `"not-equal"` is returned immediately if the initial `value` does not equal what is stored at `index`.
- `"ok"` is returned if woken up by a call to `Atomics.notify()`, **regardless of whether the expected value has changed**.
- `"timed-out"` is returned if a sleeping wait exceeds the specified `timeout` without being woken up by `Atomics.notify()`.

### Exceptions

- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown in one of the following cases:
    - If `typedArray` is not an [Int32Array](Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md) or [BigInt64Array](Web-JavaScript-Reference-Global_Objects-BigInt64Array--9ec3bb5341.md) that views a [SharedArrayBuffer](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md).
    - If the current thread cannot be blocked (for example, because it's the main thread).
- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if `index` is out of bounds in the `typedArray`.

## Examples

Note that these examples cannot be run directly from the console or an arbitrary web page, because `SharedArrayBuffer` is not defined unless its [security requirements](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md) are met.

### Using Atomics.wait()

Given a shared `Int32Array`:

```js
// Create a SharedArrayBuffer with a size in bytes
const sab = new SharedArrayBuffer(1024);
const int32 = new Int32Array(sab);
```

A reading thread is sleeping and waiting on location 0 because the provided `value` matches what is stored at the provided `index`.
The reading thread will not move on until the writing thread has called `Atomics.notify()` on position 0 of the provided `typedArray`.
Note that if, after being woken up, the value of location 0 has not been changed by the writing thread, the reading thread will **not** go back to sleep, but will continue on.

```js
Atomics.wait(int32, 0, 0);
console.log(int32[0]); // 123
```

A writing thread stores a new value and notifies the waiting thread once it has
written:

```js
console.log(int32[0]); // 0;
Atomics.store(int32, 0, 123);
Atomics.notify(int32, 0, 1);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Atomics/wait)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Atomics/wait)

## See also

- [Atomics](Web-JavaScript-Reference-Global_Objects-Atomics--7022c380af.md)
- [Atomics.waitAsync()](Web-JavaScript-Reference-Global_Objects-Atomics-waitAsync--7bb62d10b2.md)
- [Atomics.notify()](Web-JavaScript-Reference-Global_Objects-Atomics-notify--f08b3b00bc.md)
