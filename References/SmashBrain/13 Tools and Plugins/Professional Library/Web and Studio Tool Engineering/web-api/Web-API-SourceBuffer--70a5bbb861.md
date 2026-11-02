---
title: MDN — SourceBuffer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5ca891e24f7869827c5cf28bda246a253a2fd6b872fffcefc2dab7ee0205f6e3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 437
---

# MDN — SourceBuffer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [MediaSource](Web-API-MediaSource--4eaee48aa6.md) · [SourceBuffer: abort() method](Web-API-SourceBuffer-abort--4710793efd.md) · [SourceBuffer: appendBuffer() method](Web-API-SourceBuffer-appendBuffer--ffac47b859.md) · [SourceBuffer: appendWindowStart property](Web-API-SourceBuffer-appendWindowStart--6189cccc3e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sourcebuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sourcebuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SourceBuffer`

## Reference text

*[worker availability: see upstream page]*

The **`SourceBuffer`** interface represents a chunk of media to be passed into an [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) and played, via a [MediaSource](Web-API-MediaSource--4eaee48aa6.md) object. This can be made up of one or several media segments.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer)

## Instance properties

- [SourceBuffer.appendWindowEnd](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/appendWindowEnd)
  - : Controls the timestamp for the end of the append window.
- [SourceBuffer.appendWindowStart](Web-API-SourceBuffer-appendWindowStart--6189cccc3e.md)
  - : Controls the timestamp for the start of the [append window](https://w3c.github.io/media-source/#append-window). This is a timestamp range that can be used to filter what media data is appended to the `SourceBuffer`. Coded media frames with timestamps within this range will be appended, whereas those outside the range will be filtered out.
- [SourceBuffer.audioTracks](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/audioTracks) *[read-only]*
  - : A list of the audio tracks currently contained inside the `SourceBuffer`.
- [SourceBuffer.buffered](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/buffered) *[read-only]*
  - : Returns the time ranges that are currently buffered in the `SourceBuffer`.
- [SourceBuffer.mode](Web-API-SourceBuffer-mode--bdace059c1.md)
  - : Controls how the order of media segments in the `SourceBuffer` is handled, in terms of whether they can be appended in any order, or they have to be kept in a strict sequence.
- [SourceBuffer.textTracks](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/textTracks) *[read-only]* *[experimental]*
  - : A list of the text tracks currently contained inside the `SourceBuffer`.
- [SourceBuffer.timestampOffset](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/timestampOffset)
  - : Controls the offset applied to timestamps inside media segments that are subsequently appended to the `SourceBuffer`.
- [SourceBuffer.updating](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/updating) *[read-only]*
  - : A boolean indicating whether the `SourceBuffer` is currently being updated — i.e., whether an [appendBuffer()](Web-API-SourceBuffer-appendBuffer--ffac47b859.md) or [remove()](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/remove) operation is currently in progress.
- [SourceBuffer.videoTracks](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/videoTracks) *[read-only]*
  - : A list of the video tracks currently contained inside the `SourceBuffer`.

## Instance methods

_Inherits methods from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [SourceBuffer.abort()](Web-API-SourceBuffer-abort--4710793efd.md)
  - : Aborts the current segment and resets the segment parser.
- [SourceBuffer.appendBuffer()](Web-API-SourceBuffer-appendBuffer--ffac47b859.md)
  - : Appends media segment data from an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md) or a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) object to the `SourceBuffer`.
- [SourceBuffer.appendBufferAsync()](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/appendBufferAsync) [Upstream template: Non-standard_Inline] *[experimental]*
  - : Starts the process of asynchronously appending the specified buffer to the `SourceBuffer`. Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which is fulfilled once the buffer has been appended.
- [SourceBuffer.changeType()](Web-API-SourceBuffer-changeType--63f555980b.md)
  - : Changes the [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type) that future calls to [appendBuffer()](Web-API-SourceBuffer-appendBuffer--ffac47b859.md) will expect the new data to conform to.
- [SourceBuffer.remove()](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/remove)
  - : Removes media segments within a specific time range from the `SourceBuffer`.
- [SourceBuffer.removeAsync()](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/removeAsync) [Upstream template: Non-standard_Inline] *[experimental]*
  - : Starts the process of asynchronously removing media segments in the specified range from the `SourceBuffer`. Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which is fulfilled once all matching segments have been removed.

## Events

- [abort](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/abort_event)
  - : Fired when the buffer appending is aborted, because the [SourceBuffer.abort()](Web-API-SourceBuffer-abort--4710793efd.md) or [MediaSource.removeSourceBuffer()](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/removeSourceBuffer) method is called while the [SourceBuffer.appendBuffer()](Web-API-SourceBuffer-appendBuffer--ffac47b859.md) algorithm is still running. [SourceBuffer.updating](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/updating) changes from `true` to `false`.
- [error](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/error_event)
  - : Fired when an error occurs during the processing of an [appendBuffer()](Web-API-SourceBuffer-appendBuffer--ffac47b859.md) operation. [SourceBuffer.updating](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/updating) changes from `true` to `false`.
- [update](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/update_event)
  - : Fired whenever [SourceBuffer.appendBuffer()](Web-API-SourceBuffer-appendBuffer--ffac47b859.md) or [SourceBuffer.remove()](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/remove) completes. [SourceBuffer.updating](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/updating) changes from `true` to `false`.
- [updateend](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/updateend_event)
  - : Fired after the (not necessarily successful) completion of an [appendBuffer()](Web-API-SourceBuffer-appendBuffer--ffac47b859.md) or [remove()](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/remove) operation. This event is fired after the `update`, `error`, or `abort` events.
- [updatestart](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/updatestart_event)
  - : Fired when an [appendBuffer()](Web-API-SourceBuffer-appendBuffer--ffac47b859.md) or [remove()](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/remove) operation begins. [updating](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/updating) changes from `false` to `true`.

## Examples

### Loading a video chunk by chunk

The following example loads a video chunk by chunk as fast as possible, playing it as soon as it can.

You can see the complete code at <https://github.com/mdn/dom-examples/tree/main/sourcebuffer> and try the demo live at <https://mdn.github.io/dom-examples/sourcebuffer/>.

```js
const video = document.querySelector("video");

const assetURL = "frag_bunny.mp4";
// Need to be specific for Blink regarding codecs
const mimeCodec = 'video/mp4; codecs="avc1.42E01E, mp4a.40.2"';

function loadVideo() {
  if (MediaSource.isTypeSupported(mimeCodec)) {
    const mediaSource = new MediaSource();
    console.log(mediaSource.readyState); // closed
    video.src = URL.createObjectURL(mediaSource);
    mediaSource.addEventListener("sourceopen", sourceOpen);
  } else {
    console.error("Unsupported MIME type or codec: ", mimeCodec);
  }
}

async function sourceOpen() {
  console.log(this.readyState); // open
  const sourceBuffer = this.addSourceBuffer(mimeCodec);
  const response = await fetch(assetURL);
  const buffer = await response.arrayBuffer();
  sourceBuffer.addEventListener("updateend", () => {
    this.endOfStream();
    video.play();
    console.log(this.readyState); // ended
  });
  sourceBuffer.appendBuffer(buffer);
}

const load = document.querySelector("#load");
load.addEventListener("click", loadVideo);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer)

## See also

- [MediaSource](Web-API-MediaSource--4eaee48aa6.md)
- [SourceBufferList](https://developer.mozilla.org/en-US/docs/Web/API/SourceBufferList)
