---
title: MDN — The structured clone algorithm
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Structured_clone_algorithm
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f2e74a76e3930fd9ebbb5ae59cec5617fdf4cd5ce392c84ca01681d93439205f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 349
---

# MDN — The structured clone algorithm

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioData](Web-API-AudioData--30f7a6d2d5.md) · [Blob](Web-API-Blob--ebae84163e.md) · [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Structured_clone_algorithm) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_workers_api/structured_clone_algorithm/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_workers_api/structured_clone_algorithm/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Web Workers API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Structured_clone_algorithm)

The **structured clone algorithm** copies complex JavaScript objects.
It is used internally when invoking [structuredClone()](Web-API-WorkerGlobalScope-structuredClone--afa1b83751.md), to transfer data between [Workers](Web-API-Worker--631c914a06.md) via [postMessage()](Web-API-Worker-postMessage--ae9f29577b.md), storing objects with [IndexedDB](https://developer.mozilla.org/en-US/docs/Glossary/IndexedDB), or copying objects for [other APIs](#see_also).

It clones by recursing through the input object while maintaining a map of previously visited references, to avoid infinitely traversing cycles.

## Things that don't work with structured clone

- [Function](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) objects cannot be duplicated by the structured clone algorithm; attempting to throws a `DataCloneError` exception.
- Cloning DOM nodes likewise throws a `DataCloneError` exception.
- Certain object properties are not preserved:
  - The `lastIndex` property of [RegExp](../web-javascript/Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) objects is not preserved.
  - Property descriptors, setters, getters, and similar metadata-like features are not duplicated.
    For example, if an object is marked readonly with a [property descriptor](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--001406f747.md), it will be read/write in the duplicate, since that's the default.
  - The prototype chain is not walked or duplicated.
  - [Class private elements](../web-javascript/Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md) are not duplicated. (Although internal fields of built-in types may.)

## Supported types

### JavaScript types

- [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)
- [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)
- [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md)
- [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md)
- [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md)
- [Error](../web-javascript/Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md) types (but see [Error types](#error_types) below).
- [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md)
- [Number](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md)
- [Object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) objects: but only plain objects (e.g., from object literals).
- [Primitive types](../web-javascript/Web-JavaScript-Guide-Data_structures--9be14f31a3.md), except `symbol`.
- [RegExp](../web-javascript/Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md): but note that `lastIndex` is not preserved.
- [Set](../web-javascript/Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md)
- [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md)
- [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)

#### Error types

For `Error` types, the error name must be one of: [Error](../web-javascript/Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md), [EvalError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/EvalError), [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md), [ReferenceError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ReferenceError), [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError), [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md), [URIError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/URIError) (or will be set to "Error").

Browsers must serialize the properties `name` and `message`, and are expected to serialize other "interesting" properties of the errors such as `stack`, `cause`, etc.

[AggregateError](../web-javascript/Web-JavaScript-Reference-Global_Objects-AggregateError--45a7bb96d5.md) support is expected to be added to the specification in [whatwg/html#5749](https://github.com/whatwg/html/pull/5749) (and is already supported in some browsers).

### Web/API types

- [AudioData](Web-API-AudioData--30f7a6d2d5.md)
- [Blob](Web-API-Blob--ebae84163e.md)
- [CropTarget](https://developer.mozilla.org/en-US/docs/Web/API/CropTarget)
- [CryptoKey](Web-API-CryptoKey--4dec4f8b68.md)
- [DOMException](Web-API-DOMException--e2b088cb9e.md): browsers must serialize the properties [name](https://developer.mozilla.org/en-US/docs/Web/API/DOMException/name) and [message](https://developer.mozilla.org/en-US/docs/Web/API/DOMException/message). Other attributes may also be serialized/cloned.
- [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md)
- [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md)
- [DOMPoint](Web-API-DOMPoint--d32220380e.md)
- [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md)
- [DOMQuad](Web-API-DOMQuad--348fa29369.md)
- [DOMRect](Web-API-DOMRect--644afed58e.md)
- [DOMRectReadOnly](https://developer.mozilla.org/en-US/docs/Web/API/DOMRectReadOnly)
- [EncodedAudioChunk](https://developer.mozilla.org/en-US/docs/Web/API/EncodedAudioChunk)
- [EncodedVideoChunk](https://developer.mozilla.org/en-US/docs/Web/API/EncodedVideoChunk)
- [FencedFrameConfig](https://developer.mozilla.org/en-US/docs/Web/API/FencedFrameConfig)
- [File](Web-API-File--8e419181af.md)
- [FileList](Web-API-FileList--feb71d5c59.md)
- [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md)
- [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md)
- [FileSystemHandle](Web-API-FileSystemHandle--ee6f5c7480.md)
- [GPUCompilationInfo](https://developer.mozilla.org/en-US/docs/Web/API/GPUCompilationInfo)
- [GPUCompilationMessage](Web-API-GPUCompilationMessage--66a30c722a.md)
- [GPUPipelineError](Web-API-GPUPipelineError-GPUPipelineError--a55ec2f431.md)
- [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap)
- [ImageData](Web-API-ImageData--97303801ed.md)
- [RTCCertificate](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificate)
- [RTCEncodedAudioFrame](Web-API-RTCEncodedAudioFrame--7062473c3b.md)
- [RTCEncodedVideoFrame](Web-API-RTCEncodedVideoFrame--a89288c1e8.md)
- [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md)
- [WebTransportError](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportError)

> [!NOTE]
> Serializable objects are marked up in [Web IDL files](https://github.com/w3c/webref/tree/main/ed/idl) with the attribute `[Serializable]`.

## See also

- [HTML Specification: Safe passing of structured data](https://html.spec.whatwg.org/multipage/infrastructure.html#safe-passing-of-structured-data)
- [Transferable objects](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md)
- [Window.structuredClone()](Web-API-Window-structuredClone--2aa816b89e.md)
- [WorkerGlobalScope.structuredClone()](Web-API-WorkerGlobalScope-structuredClone--afa1b83751.md)
- [window.postMessage()](Web-API-Window-postMessage--9e3b12bb0e.md)
- [Web Workers](Web-API-Web_Workers_API--375311b38e.md)
- [IndexedDB](Web-API-IndexedDB_API--e275a22abb.md)
