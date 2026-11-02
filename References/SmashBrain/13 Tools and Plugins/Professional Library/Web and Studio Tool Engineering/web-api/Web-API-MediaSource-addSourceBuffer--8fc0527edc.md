---
title: 'MDN — MediaSource: addSourceBuffer() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/addSourceBuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1e75771a31b8c4c58c5bf54b004069a4b00e23c95e5186bbc17b05566358d6d7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 192
---

# MDN — MediaSource: addSourceBuffer() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaSource](Web-API-MediaSource--4eaee48aa6.md) · [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/addSourceBuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediasource/addsourcebuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediasource/addsourcebuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.MediaSource.addSourceBuffer`

## Reference text

*[worker availability: see upstream page]*

The **`addSourceBuffer()`** method of the
[MediaSource](Web-API-MediaSource--4eaee48aa6.md) interface creates a new [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) of the
given [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type) and adds it to the `MediaSource`'s
[sourceBuffers](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/sourceBuffers) list. The new
`SourceBuffer` is also returned.

## Syntax

```js-nolint
addSourceBuffer(mimeType)
```

### Parameters

- `mimeType`
  - : A string specifying the MIME type of the
    [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) to create and add to the [MediaSource](Web-API-MediaSource--4eaee48aa6.md).

### Return value

A [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) object representing the new source buffer that has been
created and added to the media source.

### Exceptions

- `InvalidAccessError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the value specified for `mimeType` is an empty string rather than a valid
    MIME type.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [MediaSource](Web-API-MediaSource--4eaee48aa6.md) is not in the `"open"`
    [readyState](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/readyState).
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the specified `mimeType` isn't supported by the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent), or is not compatible with the MIME types of other [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) objects that are already included in the media source's [sourceBuffers](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/sourceBuffers) list.
- [QuotaExceededError](https://developer.mozilla.org/en-US/docs/Web/API/QuotaExceededError)
  - : Thrown if the user agent can't handle any more `SourceBuffer` objects, or creating
    a new `SourceBuffer` using the given `mimeType` would result in
    an [unsupported configuration of `SourceBuffer`s](https://w3c.github.io/media-source/#sourcebuffer-configuration).

## Examples

The following snippet is from an example written by Nick Desaulniers ([view the full demo live](https://nickdesaulniers.github.io/netfix/demo/bufferAll.html), or [download the source](https://github.com/nickdesaulniers/netfix/blob/gh-pages/demo/bufferAll.html) for further investigation). The function `getMediaSource()`, which is not defined here, returns a `MediaSource`.

```js
const assetURL = "frag_bunny.mp4";
// Need to be specific for Blink regarding codecs
// ./mp4info frag_bunny.mp4 | grep Codec
const mimeCodec = 'video/mp4; codecs="avc1.42E01E, mp4a.40.2"';
const mediaSource = getMediaSource();

if ("MediaSource" in window && MediaSource.isTypeSupported(mimeCodec)) {
  console.log(mediaSource.readyState); // closed
  mediaSource.addEventListener("sourceopen", sourceOpen);
  video.src = URL.createObjectURL(mediaSource);
} else {
  console.error("Unsupported MIME type or codec: ", mimeCodec);
}

function sourceOpen() {
  console.log(this.readyState); // open
  const sourceBuffer = mediaSource.addSourceBuffer(mimeCodec);
  fetchAB(assetURL, (buf) => {
    sourceBuffer.addEventListener("updateend", () => {
      mediaSource.endOfStream();
      video.play();
      console.log(mediaSource.readyState); // ended
    });
    sourceBuffer.appendBuffer(buf);
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/addSourceBuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/addSourceBuffer)

## See also

- [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md)
- [SourceBufferList](https://developer.mozilla.org/en-US/docs/Web/API/SourceBufferList)
