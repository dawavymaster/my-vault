---
title: MDN — ManagedSourceBuffer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ManagedSourceBuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 08e7da9aaae279d5dcf29b77cd5c5d3dfa266c6cf3fcf5c594a850e829554b3d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 168
upstream_status:
- experimental
---

# MDN — ManagedSourceBuffer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BufferedChangeEvent: BufferedChangeEvent() constructor](Web-API-BufferedChangeEvent-BufferedChangeEvent--57fe527cdf.md) · [ManagedMediaSource](Web-API-ManagedMediaSource--7093fe5fc2.md) · [MediaSource](Web-API-MediaSource--4eaee48aa6.md) · [MediaSource: addSourceBuffer() method](Web-API-MediaSource-addSourceBuffer--8fc0527edc.md) · [MediaSource: endOfStream() method](Web-API-MediaSource-endOfStream--613e7b5c96.md) · [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ManagedSourceBuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/managedsourcebuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/managedsourcebuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ManagedSourceBuffer`

## Reference text

*[worker availability: see upstream page]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ManagedSourceBuffer)

The **`ManagedSourceBuffer`** interface of the [Media Source Extensions API](https://developer.mozilla.org/en-US/docs/Web/API/Media%20Source%20Extensions%20API) is a [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) that is created by a [ManagedMediaSource](Web-API-ManagedMediaSource--7093fe5fc2.md) when [addSourceBuffer()](Web-API-MediaSource-addSourceBuffer--8fc0527edc.md) is called. It inherits all the properties and methods of `SourceBuffer`, and additionally fires a [bufferedchange](https://developer.mozilla.org/en-US/docs/Web/API/ManagedSourceBuffer/bufferedchange_event) event whenever the buffered ranges change — including when the user agent evicts content as part of its memory cleanup algorithm.

Applications should listen for the `bufferedchange` event to track changes to buffered data, since a `ManagedMediaSource` may evict content at any time for reasons such as memory or hardware limitations.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ManagedSourceBuffer)

## Instance properties

_Inherits properties from its parent interface, [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md)._

## Instance methods

_Inherits methods from its parent interface, [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md)._

## Events

_Also inherits events from its parent interface, [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md)._

- [bufferedchange](https://developer.mozilla.org/en-US/docs/Web/API/ManagedSourceBuffer/bufferedchange_event) *[experimental]*
  - : Fired when the `ManagedSourceBuffer`'s buffered range changes, following a call to [appendBuffer()](Web-API-SourceBuffer-appendBuffer--ffac47b859.md), [remove()](https://developer.mozilla.org/en-US/docs/Web/API/SourceBuffer/remove), [endOfStream()](Web-API-MediaSource-endOfStream--613e7b5c96.md), or as a consequence of the user agent running the memory cleanup algorithm.

## Examples

### Listening for buffered range changes

This example sets up a [ManagedMediaSource](Web-API-ManagedMediaSource--7093fe5fc2.md), adds a `ManagedSourceBuffer`, fetches a fragmented MP4 file, and listens for the `bufferedchange` event to log any changes to the buffered ranges.

```js
const videoUrl =
  "https://mdn.github.io/shared-assets/videos/flower-fragmented.mp4";
const mediaType = 'video/mp4; codecs="avc1.64001F, mp4a.40.2"';

if (ManagedMediaSource.isTypeSupported(mediaType)) {
  const source = new ManagedMediaSource();
  const video = document.createElement("video");

  video.controls = true;
  video.disableRemotePlayback = true;
  video.src = URL.createObjectURL(source);
  document.body.appendChild(video);

  source.addEventListener("sourceopen", async () => {
    const sourceBuffer = source.addSourceBuffer(mediaType);

    sourceBuffer.addEventListener("bufferedchange", (event) => {
      for (let i = 0; i < event.addedRanges.length; i++) {
        console.log(
          `Added: ${event.addedRanges.start(i)}s - ${event.addedRanges.end(i)}s`,
        );
      }
    });

    const response = await fetch(videoUrl);
    const data = await response.arrayBuffer();
    sourceBuffer.appendBuffer(data);
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ManagedSourceBuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ManagedSourceBuffer)

## See also

- [ManagedMediaSource](Web-API-ManagedMediaSource--7093fe5fc2.md)
- [BufferedChangeEvent](Web-API-BufferedChangeEvent-BufferedChangeEvent--57fe527cdf.md)
- [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md)
- [MediaSource](Web-API-MediaSource--4eaee48aa6.md)
