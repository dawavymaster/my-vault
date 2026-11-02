---
title: MDN — MediaSource
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaSource
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8994b568c3e997657d60484daa54e3a9047e514f5038eb13f3bc5c220d359f03
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 452
---

# MDN — MediaSource

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DedicatedWorkerGlobalScope: postMessage() method](Web-API-DedicatedWorkerGlobalScope-postMessage--3280c83f24.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [HTMLMediaElement: play() method](Web-API-HTMLMediaElement-play--5fdbed9676.md) · [HTMLMediaElement: srcObject property](Web-API-HTMLMediaElement-srcObject--9aec70883e.md) · [MediaSource: addSourceBuffer() method](Web-API-MediaSource-addSourceBuffer--8fc0527edc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediasource/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediasource/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MediaSource`

## Reference text

*[worker availability: see upstream page]*

The **`MediaSource`** interface of the [Media Source Extensions API](https://developer.mozilla.org/en-US/docs/Web/API/Media%20Source%20Extensions%20API) represents a source of media data for an [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) object. A `MediaSource` object can be attached to a [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) to be played in the user agent.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource)

## Constructor

- [MediaSource()](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/MediaSource)
  - : Constructs and returns a new `MediaSource` object with no associated source buffers.

## Instance properties

- [MediaSource.activeSourceBuffers](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/activeSourceBuffers) *[read-only]*
  - : Returns a [SourceBufferList](https://developer.mozilla.org/en-US/docs/Web/API/SourceBufferList) object containing a subset of the [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) objects contained within [MediaSource.sourceBuffers](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/sourceBuffers) — the list of objects providing the selected video track, enabled audio tracks, and shown/hidden text tracks.
- [MediaSource.duration](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/duration)
  - : Gets and sets the duration of the current media being presented.
- [MediaSource.handle](Web-API-MediaSource-handle--9506cdb326.md) *[read-only]*
  - : Inside a dedicated worker, returns a [MediaSourceHandle](Web-API-MediaSourceHandle--a213206bfc.md) object, a proxy for the `MediaSource` that can be transferred from the worker back to the main thread and attached to a media element via its [HTMLMediaElement.srcObject](Web-API-HTMLMediaElement-srcObject--9aec70883e.md) property.
- [MediaSource.readyState](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/readyState) *[read-only]*
  - : Returns an enum representing the state of the current `MediaSource`, whether it is not currently attached to a media element (`closed`), attached and ready to receive [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) objects (`open`), or attached but the stream has been ended via [MediaSource.endOfStream()](Web-API-MediaSource-endOfStream--613e7b5c96.md) (`ended`.)
- [MediaSource.sourceBuffers](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/sourceBuffers) *[read-only]*
  - : Returns a [SourceBufferList](https://developer.mozilla.org/en-US/docs/Web/API/SourceBufferList) object containing the list of [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) objects associated with this `MediaSource`.

## Static properties

- [MediaSource.canConstructInDedicatedWorker](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/canConstructInDedicatedWorker_static) *[read-only]*
  - : A boolean; returns `true` if `MediaSource` worker support is implemented, providing a low-latency feature detection mechanism.

## Instance methods

_Inherits methods from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [MediaSource.addSourceBuffer()](Web-API-MediaSource-addSourceBuffer--8fc0527edc.md)
  - : Creates a new [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) of the given MIME type and adds it to the [MediaSource.sourceBuffers](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/sourceBuffers) list.
- [MediaSource.clearLiveSeekableRange()](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/clearLiveSeekableRange)
  - : Clears a seekable range previously set with a call to `setLiveSeekableRange()`.
- [MediaSource.endOfStream()](Web-API-MediaSource-endOfStream--613e7b5c96.md)
  - : Signals the end of the stream.
- [MediaSource.removeSourceBuffer()](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/removeSourceBuffer)
  - : Removes the given [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) from the [MediaSource.sourceBuffers](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/sourceBuffers) list.
- [MediaSource.setLiveSeekableRange()](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/setLiveSeekableRange)
  - : Sets the range that the user can seek to in the media element.

## Static methods

- [MediaSource.isTypeSupported()](Web-API-MediaSource-isTypeSupported_static--6165608d16.md)
  - : Returns a boolean value indicating whether the current user agent supports the given MIME type — this is, if it can successfully create [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) objects for that MIME type.

## Events

- [sourceclose](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/sourceclose_event)
  - : Fired when the `MediaSource` instance is not attached to a media element anymore.
- [sourceended](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/sourceended_event)
  - : Fired when the `MediaSource` instance is still attached to a media element, but [endOfStream()](Web-API-MediaSource-endOfStream--613e7b5c96.md) has been called.
- [sourceopen](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/sourceopen_event)
  - : Fired when a media element has opened the `MediaSource` instance and it is ready for data to be appended to the [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) objects in [sourceBuffers](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/sourceBuffers).

## Examples

### Complete basic example

The following basic example loads a video using [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) and plays it as soon as it can. This example can be [viewed live here](https://nickdesaulniers.github.io/netfix/demo/bufferAll.html) (you can also [download the source](https://github.com/nickdesaulniers/netfix/blob/gh-pages/demo/bufferAll.html) for further investigation).

```js
const video = document.querySelector("video");

const assetURL = "frag_bunny.mp4";
// Need to be specific for Blink regarding codecs
// ./mp4info frag_bunny.mp4 | grep Codec
const mimeCodec = 'video/mp4; codecs="avc1.42E01E, mp4a.40.2"';
let mediaSource;

if ("MediaSource" in window && MediaSource.isTypeSupported(mimeCodec)) {
  mediaSource = new MediaSource();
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

function fetchAB(url, cb) {
  console.log(url);
  const xhr = new XMLHttpRequest();
  xhr.open("get", url);
  xhr.responseType = "arraybuffer";
  xhr.onload = () => {
    cb(xhr.response);
  };
  xhr.send();
}
```

### Constructing a `MediaSource` in a dedicated worker and passing it to the main thread

The [handle](Web-API-MediaSource-handle--9506cdb326.md) property can be accessed inside a dedicated worker, and the resulting [MediaSourceHandle](Web-API-MediaSourceHandle--a213206bfc.md) object is then transferred over to the thread that created the worker (in this case, the main thread) via a [postMessage()](Web-API-DedicatedWorkerGlobalScope-postMessage--3280c83f24.md) call:

```js
// Inside dedicated worker
let mediaSource = new MediaSource();
let handle = mediaSource.handle;
// Transfer the handle to the context that created the worker
postMessage({ arg: handle }, [handle]);

mediaSource.addEventListener("sourceopen", () => {
  // Await sourceopen on MediaSource before creating SourceBuffers
  // and populating them with fetched media — MediaSource won't
  // accept creation of SourceBuffers until it is attached to the
  // HTMLMediaElement and its readyState is "open"
});
```

Over in the main thread, we receive the handle via a [message](https://developer.mozilla.org/en-US/docs/Web/API/Worker/message_event) event handler, attach it to a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) via its [HTMLMediaElement.srcObject](Web-API-HTMLMediaElement-srcObject--9aec70883e.md) property, and [play](Web-API-HTMLMediaElement-play--5fdbed9676.md) the video:

```js
worker.addEventListener("message", (msg) => {
  let mediaSourceHandle = msg.data.arg;
  video.srcObject = mediaSourceHandle;
  video.play();
});
```

> [!NOTE]
> [MediaSourceHandle](Web-API-MediaSourceHandle--a213206bfc.md)s cannot be successfully transferred into or via a shared worker or service worker.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource)

## See also

- [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md)
- [SourceBufferList](https://developer.mozilla.org/en-US/docs/Web/API/SourceBufferList)
