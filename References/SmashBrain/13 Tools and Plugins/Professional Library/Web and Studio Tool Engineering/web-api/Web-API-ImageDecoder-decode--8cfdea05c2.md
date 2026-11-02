---
title: 'MDN — ImageDecoder: decode() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ImageDecoder/decode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6a7cb6c22f6c27b960ea98e9ca38fc81d944f45eedfe880570928e1ae000e941
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 218
---

# MDN — ImageDecoder: decode() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [ImageDecoder: ImageDecoder() constructor](Web-API-ImageDecoder-ImageDecoder--6248511edf.md) · [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) · [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ImageDecoder/decode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/imagedecoder/decode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/imagedecoder/decode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ImageDecoder.decode`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`decode()`** method of the [ImageDecoder](Web-API-ImageDecoder-ImageDecoder--6248511edf.md) interface enqueues a control message to decode the frame of an image.

## Syntax

```js-nolint
decode()
decode(options)
```

### Parameters

- `options` *[optional]*
  - : An object containing the following members:
    - `frameIndex` *[optional]*
      - : An integer representing the index of the frame to decode. Defaults to `0` (the first frame).
    - `completeFramesOnly` *[optional]*
      - : A [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) defaulting to `true`.
        When `true`, the `Promise` returned by the method resolves only when the image is fully decoded.
        When `false`, the method will return a new `Promise` that may resolve with a partially decoded image.
        The method can be called repeatedly until `result.complete` is true, with each step providing an image with the next available level of detail.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an object containing the following members:

- `image`
  - : A [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) containing the decoded image.
- `complete`
  - : A [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md), if `true` indicates that `image` contains the final full-detail output.

### Exceptions

If an error occurs, the promise will resolve with following exception:

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if any of the following conditions apply:
    - `close` is true, meaning [close()](https://developer.mozilla.org/en-US/docs/Web/API/ImageDecoder/close) has already been called.
    - The requested frame does not exist.

## Examples

### Synchronous decoding of a completed image frame

The following example decodes the second frame (at index `1`) and prints the resulting [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) to the console.

```js
let result = await imageDecoder.decode({ frameIndex: 1 });
console.log(result.image);
```

### Partial decoding of a progressive image frame

The following example decodes the first frame repeatedly until it's complete:

```js
let complete = false;
while (!complete) {
  // The promise returned by `decode()` will only resolve when a new
  // level of detail is available or the frame is complete. I.e.,
  // calling `decode()` in a loop like this won't needlessly spin.
  let result = await imageDecoder.decode({ completeFramesOnly: false });

  // Do something with `result.image`.

  complete = result.complete;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ImageDecoder/decode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ImageDecoder/decode)
