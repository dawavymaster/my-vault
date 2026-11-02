---
title: MDN — SharedArrayBuffer() constructor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer/SharedArrayBuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5fabab72bcef59b1cb02a22e0948101c42246a24720eb4162b064d001a8185fe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 273
---

# MDN — SharedArrayBuffer() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript typed arrays](Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) · [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [Atomics](Web-JavaScript-Reference-Global_Objects-Atomics--7022c380af.md) · [SharedArrayBuffer](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md) · [SharedArrayBuffer.prototype.grow()](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer-grow--8437f8105f.md) · [SharedArrayBuffer.prototype.maxByteLength](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer-maxByte--caf1b7034c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer/SharedArrayBuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/sharedarraybuffer/sharedarraybuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/sharedarraybuffer/sharedarraybuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-constructor`
- browser-compat: `javascript.builtins.SharedArrayBuffer.SharedArrayBuffer`

## Reference text

> [!NOTE]
> The `SharedArrayBuffer` constructor may not always be globally available unless certain [security requirements](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md) are met.

The **`SharedArrayBuffer()`** constructor creates [SharedArrayBuffer](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md) objects.

## Syntax

```js-nolint
new SharedArrayBuffer(length)
new SharedArrayBuffer(length, options)
```

> [!NOTE]
> `SharedArrayBuffer()` can only be constructed with [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md). Attempting to call it without `new` throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).

### Parameters

- `length`
  - : The size, in bytes, of the array buffer to create.
- `options` *[optional]*
  - : An object, which can contain the following properties:
    - `maxByteLength` *[optional]*
      - : The maximum size, in bytes, that the shared array buffer can be resized to.

### Return value

A new `SharedArrayBuffer` object of the specified size, with its [maxByteLength](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer-maxByte--caf1b7034c.md) property set to the specified `maxByteLength` if one was specified. Its contents are initialized to 0.

## Examples

Note that these examples cannot be run directly from the console or an arbitrary web page, because `SharedArrayBuffer` is not defined unless its [security requirements](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md) are met.

### Basic usage

Create a buffer specifying its size in bytes.

```js
// Create a SharedArrayBuffer with a size in bytes
const buffer = new SharedArrayBuffer(8);

console.log(buffer.byteLength); // 8
```

### Always use the new operator to create a SharedArrayBuffer

`SharedArrayBuffer` constructors are required to be constructed with a [new](Web-JavaScript-Reference-Operators-new--d988be5629.md) operator. Calling a `SharedArrayBuffer` constructor as a function without `new` will throw a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).

```js example-bad
const sab = SharedArrayBuffer(1024);
// TypeError: calling a builtin SharedArrayBuffer constructor
// without new is forbidden
```

```js example-good
const sab = new SharedArrayBuffer(1024);
```

### Growing a growable SharedArrayBuffer

In this example, we create an 8-byte buffer that is growable to a max length of 16 bytes, then [grow()](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer-grow--8437f8105f.md) it to 12 bytes:

```js
const buffer = new SharedArrayBuffer(8, { maxByteLength: 16 });

buffer.grow(12);
```

> [!NOTE]
> It is recommended that `maxByteLength` is set to the smallest value possible for your use case. It should never exceed `1073741824` (1GB), to reduce the risk of out-of-memory errors.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer/SharedArrayBuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer/SharedArrayBuffer)

## See also

- [Atomics](Web-JavaScript-Reference-Global_Objects-Atomics--7022c380af.md)
- [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)
- [JavaScript typed arrays](Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) guide
