---
title: 'MDN — MediaSource: endOfStream() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/endOfStream
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fb070f6f64a1d581878f73a97c44a51ed58083c12a5c225e5e9321d71a033a1f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 239
---

# MDN — MediaSource: endOfStream() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaSource](Web-API-MediaSource--4eaee48aa6.md) · [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) · [Window: fetch() method](Web-API-Window-fetch--920006feb5.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/endOfStream) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediasource/endofstream/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediasource/endofstream/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.MediaSource.endOfStream`

## Reference text

*[worker availability: see upstream page]*

The **`endOfStream()`** method of the
[MediaSource](Web-API-MediaSource--4eaee48aa6.md) interface signals the end of the stream.

## Syntax

```js-nolint
endOfStream()
endOfStream(endOfStreamError)
```

### Parameters

- `endOfStreamError` *[optional]*
  - : A string representing an error to throw when the end of the stream
    is reached. The possible values are:
    - `network`
      - : Terminates playback and signals that a network error has
        occurred. This can be used create a custom error handler related to media streams.
        For example, you might have a function that handles media chunk requests, separate
        from other network requests. When you make a [fetch()](Web-API-Window-fetch--920006feb5.md) request for a media
        chunk and receive a network error, you might want
        to call `endOfStream('network')`, display a descriptive message in the
        UI, and maybe retry the network request immediately or wait until the network is
        back up (via some kind of polling.)
    - `decode`
      - : Terminates playback and signals that a decoding error has
        occurred. This can be used to indicate that a parsing error has occurred while
        fetching media data; maybe the data is corrupt, or is encoded using a codec that
        the browser doesn't know how to decode.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if [MediaSource.readyState](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/readyState) is not equal to `open`, or one or more of the [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) objects in [MediaSource.sourceBuffers](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/sourceBuffers) are being updated (i.e., their [SourceBuffer.updating](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/updating) property is
    `true`.)

## Examples

The following snippet is from an example written by Nick Desaulniers ([view the full demo live](https://nickdesaulniers.github.io/netfix/demo/bufferAll.html), or [download the source](https://github.com/nickdesaulniers/netfix/blob/gh-pages/demo/bufferAll.html) for further investigation). The function `getMediaSource()`, which is not defined here, returns a `MediaSource`.

```js
const assetURL = "frag_bunny.mp4";
// Need to be specific for Blink regarding codecs
// ./mp4info frag_bunny.mp4 | grep Codec
const mimeCodec = 'video/mp4; codecs="avc1.42E01E, mp4a.40.2"';

let mediaSource;

if ("MediaSource" in window && MediaSource.isTypeSupported(mimeCodec)) {
  mediaSource = getMediaSource();
  console.log(mediaSource.readyState); // closed
  video.src = URL.createObjectURL(mediaSource);
  mediaSource.addEventListener("sourceopen", sourceOpen);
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/endOfStream)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/endOfStream)

## See also

- [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md)
- [SourceBufferList](https://developer.mozilla.org/en-US/docs/Web/API/SourceBufferList)
