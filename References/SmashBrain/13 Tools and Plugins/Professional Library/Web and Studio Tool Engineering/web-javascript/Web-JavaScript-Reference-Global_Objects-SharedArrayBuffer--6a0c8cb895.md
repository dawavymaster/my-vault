---
title: MDN — SharedArrayBuffer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a082d168bb0cb3758adf1852a2265a9bea87128e6e24c8e2c4a7d2876fead76a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1042
---

# MDN — SharedArrayBuffer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext: getBufferSubData() method](../web-api/Web-API-WebGL2RenderingContext-getBufferSubData--f5130b9756.md) · [WebGLRenderingContext: bufferData() method](../web-api/Web-API-WebGLRenderingContext-bufferData--98fb6932fb.md) · [Web Workers API](../web-api/Web-API-Web_Workers_API--375311b38e.md) · [The structured clone algorithm](../web-api/Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md) · [Transferable objects](../web-api/Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) · [Window: crossOriginIsolated property](../web-api/Web-API-Window-crossOriginIsolated--d1def33378.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/sharedarraybuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/sharedarraybuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.SharedArrayBuffer`

## Reference text

The **`SharedArrayBuffer`** object is used to represent a generic raw binary data buffer, similar to the [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) object, but in a way that they can be used to create views on shared memory. A `SharedArrayBuffer` is not a [Transferable Object](../web-api/Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md), unlike an `ArrayBuffer` which is transferable.

## Description

To share memory using `SharedArrayBuffer` objects from one agent in the cluster to another (an agent is either the web page's main program or one of its web workers), [`postMessage`](../web-api/Web-API-Worker-postMessage--ae9f29577b.md) and [structured cloning](../web-api/Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md) is used.

The structured clone algorithm accepts `SharedArrayBuffer` objects and typed arrays mapped onto `SharedArrayBuffer` objects. In both cases, the `SharedArrayBuffer` object is transmitted to the receiver resulting in a new, private `SharedArrayBuffer` object in the receiving agent (just as for [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)). However, the shared data block referenced by the two `SharedArrayBuffer` objects is the same data block, and a side effect to the block in one agent will eventually become visible in the other agent.

```js
const sab = new SharedArrayBuffer(1024);
worker.postMessage(sab);
```

Shared memory can be created and updated simultaneously in workers or the main thread. Depending on the system (the CPU, the OS, the Browser) it can take a while until the change is propagated to all contexts. To synchronize, [atomic](Web-JavaScript-Reference-Global_Objects-Atomics--7022c380af.md) operations are needed.

`SharedArrayBuffer` objects are used by some web APIs, such as:

- [`WebGLRenderingContext.bufferData()`](../web-api/Web-API-WebGLRenderingContext-bufferData--98fb6932fb.md)
- [`WebGLRenderingContext.bufferSubData()`](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bufferSubData)
- [`WebGL2RenderingContext.getBufferSubData()`](../web-api/Web-API-WebGL2RenderingContext-getBufferSubData--f5130b9756.md)

### Security requirements

Shared memory and high-resolution timers were effectively [disabled at the start of 2018](https://blog.mozilla.org/security/2018/01/03/mitigations-landing-new-class-timing-attack/) in light of [Spectre](https://en.wikipedia.org/wiki/Spectre_(security_vulnerability)).
In 2020, a new, secure approach has been standardized to re-enable shared memory.

To use shared memory your document must be in a [secure context](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md) and [cross-origin isolated](../web-api/Web-API-Window-crossOriginIsolated--d1def33378.md).
You can use the [Window.crossOriginIsolated](../web-api/Web-API-Window-crossOriginIsolated--d1def33378.md) and [WorkerGlobalScope.crossOriginIsolated](../web-api/Web-API-WorkerGlobalScope-crossOriginIsolated--36936fa450.md) properties to check if the document is cross-origin isolated:

```js
const myWorker = new Worker("worker.js");

if (crossOriginIsolated) {
  const buffer = new SharedArrayBuffer(16);
  myWorker.postMessage(buffer);
} else {
  const buffer = new ArrayBuffer(16);
  myWorker.postMessage(buffer);
}
```

When cross-origin isolated, `postMessage()` no longer throws for `SharedArrayBuffer` objects, and shared memory across threads is therefore available.

### API availability

Depending on whether the above security measures are taken, the various memory-sharing APIs have different availabilities:

- The `Atomics` object is always available.
- `SharedArrayBuffer` objects are in principle always available, but unfortunately the constructor on the global object is hidden, unless the two headers mentioned above are set, for compatibility with web content. There is hope that this restriction can be removed in the future. [`WebAssembly.Memory`](../webassembly/WebAssembly-Reference-JavaScript_interface-Memory--bd99a4bd2d.md) can still be used to get an instance.
- Unless the two headers mentioned above are set, the various `postMessage()` APIs will throw for `SharedArrayBuffer` objects. If they are set, `postMessage()` on `Window` objects and dedicated workers will function and allow for memory sharing.

### WebAssembly shared memory

[`WebAssembly.Memory`](../webassembly/WebAssembly-Reference-JavaScript_interface-Memory--bd99a4bd2d.md) objects can be created with the [`shared`](../webassembly/WebAssembly-Reference-JavaScript_interface-Memory-Memory--a6bf024811.md) constructor flag. When this flag is set to `true`, the constructed `Memory` object can be shared between workers via `postMessage()`, just like `SharedArrayBuffer`, and the backing [`buffer`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Memory/buffer) of the `Memory` object is a `SharedArrayBuffer`. Therefore, the requirements listed above for sharing a `SharedArrayBuffer` between workers also apply to sharing a `WebAssembly.Memory`.

The WebAssembly Threads proposal also defines a new set of [atomic](https://github.com/WebAssembly/threads/blob/main/proposals/threads/Overview.md#atomic-memory-accesses) instructions. Just as `SharedArrayBuffer` and its methods are unconditionally enabled (and only sharing between threads is gated on the new headers), the WebAssembly atomic instructions are also unconditionally allowed.

### Growing SharedArrayBuffers

`SharedArrayBuffer` objects can be made growable by including the `maxByteLength` option when calling the [SharedArrayBuffer()](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer-SharedA--703d4c88dd.md) constructor. You can query whether a `SharedArrayBuffer` is growable and what its maximum size is by accessing its [growable](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer/growable) and [maxByteLength](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer-maxByte--caf1b7034c.md) properties, respectively. You can assign a new size to a growable `SharedArrayBuffer` with a [grow()](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer-grow--8437f8105f.md) call. New bytes are initialized to 0.

These features make growing `SharedArrayBuffer`s more efficient — otherwise, you have to make a copy of the buffer with a new size. It also gives JavaScript parity with WebAssembly in this regard (Wasm linear memory can be resized with [`WebAssembly.Memory.prototype.grow()`](../webassembly/WebAssembly-Reference-JavaScript_interface-Memory-grow--04bd47db68.md)).

For security reasons, `SharedArrayBuffer`s cannot be reduced in size, only grown.

## Constructor

- [SharedArrayBuffer()](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer-SharedA--703d4c88dd.md)
  - : Creates a new `SharedArrayBuffer` object.

## Static properties

- [`SharedArrayBuffer[Symbol.species]`](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer-Symbol---da8aab7480.md)
  - : Returns the constructor used to construct return values from `SharedArrayBuffer` methods.

## Instance properties

These properties are defined on `SharedArrayBuffer.prototype` and shared by all `SharedArrayBuffer` instances.

- [SharedArrayBuffer.prototype.byteLength](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer/prototype/byteLength)
  - : The size, in bytes, of the array. This is established when the array is constructed and can only be changed using the [SharedArrayBuffer.prototype.grow()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer/prototype/grow) method if the `SharedArrayBuffer` is growable.
- [SharedArrayBuffer.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `SharedArrayBuffer` instances, the initial value is the [SharedArrayBuffer](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer-SharedA--703d4c88dd.md) constructor.
- [SharedArrayBuffer.prototype.growable](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer/prototype/growable)
  - : Read-only. Returns `true` if the `SharedArrayBuffer` can be grown, or `false` if not.
- [SharedArrayBuffer.prototype.maxByteLength](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer/prototype/maxByteLength)
  - : The read-only maximum length, in bytes, that the `SharedArrayBuffer` can be grown to. This is established when the array is constructed and cannot be changed.
- `SharedArrayBuffer.prototype[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"SharedArrayBuffer"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

## Instance methods

- [SharedArrayBuffer.prototype.grow()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer/prototype/grow)
  - : Grows the `SharedArrayBuffer` to the specified size, in bytes.
- [SharedArrayBuffer.prototype.slice()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer/prototype/slice)
  - : Returns a new `SharedArrayBuffer` whose contents are a copy of this `SharedArrayBuffer`'s bytes from `begin`, inclusive, up to `end`, exclusive. If either `begin` or `end` is negative, it refers to an index from the end of the array, as opposed to from the beginning.

## Examples

Note that these examples cannot be run directly from the console or and arbitrary web page, because `SharedArrayBuffer` is not defined unless its [security requirements](#security_requirements) are met.

### Creating a new SharedArrayBuffer

```js
const sab = new SharedArrayBuffer(1024);
```

### Slicing the SharedArrayBuffer

```js
sab.slice(); // SharedArrayBuffer { byteLength: 1024 }
sab.slice(2); // SharedArrayBuffer { byteLength: 1022 }
sab.slice(-2); // SharedArrayBuffer { byteLength: 2 }
sab.slice(0, 1); // SharedArrayBuffer { byteLength: 1 }
```

### Using it in a WebGL buffer

```js
const canvas = document.querySelector("canvas");
const gl = canvas.getContext("webgl");
const buffer = gl.createBuffer();
gl.bindBuffer(gl.ARRAY_BUFFER, buffer);
gl.bufferData(gl.ARRAY_BUFFER, sab, gl.STATIC_DRAW);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer)

## See also

- [Atomics](Web-JavaScript-Reference-Global_Objects-Atomics--7022c380af.md)
- [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)
- [JavaScript typed arrays](Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) guide
- [Web Workers](../web-api/Web-API-Web_Workers_API--375311b38e.md)
- [Shared Memory – a brief tutorial](https://github.com/tc39/proposal-ecmascript-sharedmem/blob/main/TUTORIAL.md) in the TC39 ecmascript-sharedmem proposal
- [A Taste of JavaScript's New Parallel Primitives](https://hacks.mozilla.org/2016/05/a-taste-of-javascripts-new-parallel-primitives/) on hacks.mozilla.org (2016)
- [COOP and COEP explained](https://docs.google.com/document/d/1zDlfvfTJ_9e8Jdc8ehuV4zMEu9ySMCiTGMS9y0GU92k/edit) by the Chrome team (2020)
- [Cross-Origin-Opener-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Opener-Policy--ddf747e57a.md)
- [Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md)
- [Cross-Origin-Resource-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Resource-Policy--36c86f453e.md)
- [Window.crossOriginIsolated](../web-api/Web-API-Window-crossOriginIsolated--d1def33378.md) and [WorkerGlobalScope.crossOriginIsolated](../web-api/Web-API-WorkerGlobalScope-crossOriginIsolated--36936fa450.md)
- [SharedArrayBuffer updates in Android Chrome 88 and Desktop Chrome 92](https://developer.chrome.com/blog/enabling-shared-array-buffer/) on developer.chrome.com (2021)
