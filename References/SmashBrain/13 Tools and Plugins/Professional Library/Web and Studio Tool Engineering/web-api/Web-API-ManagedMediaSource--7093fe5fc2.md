---
title: MDN — ManagedMediaSource
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ManagedMediaSource
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2e51b7fb0bb4e032b289f9c80044bd507d85d6f2bac6fb9b9b7c37a0b0ea6946
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 278
upstream_status:
- experimental
---

# MDN — ManagedMediaSource

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BufferedChangeEvent: BufferedChangeEvent() constructor](Web-API-BufferedChangeEvent-BufferedChangeEvent--57fe527cdf.md) · [ManagedSourceBuffer](Web-API-ManagedSourceBuffer--088d908fcb.md) · [MediaSource](Web-API-MediaSource--4eaee48aa6.md) · [MediaSource: addSourceBuffer() method](Web-API-MediaSource-addSourceBuffer--8fc0527edc.md) · [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) · [`<source>` HTML media or image source element](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ManagedMediaSource) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/managedmediasource/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/managedmediasource/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ManagedMediaSource`

## Reference text

*[worker availability: see upstream page]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ManagedMediaSource)

The **`ManagedMediaSource`** interface of the [Media Source Extensions API](https://developer.mozilla.org/en-US/docs/Web/API/Media%20Source%20Extensions%20API) is a [MediaSource](Web-API-MediaSource--4eaee48aa6.md) that actively manages its memory content. Unlike a regular `MediaSource`, the user agent can evict content from its [ManagedSourceBuffer](Web-API-ManagedSourceBuffer--088d908fcb.md) objects at any time, for reasons such as memory or hardware limitations. This makes it suitable for power-efficient streaming scenarios where the user agent needs more control over buffered media data.

When [addSourceBuffer()](Web-API-MediaSource-addSourceBuffer--8fc0527edc.md) is called on a `ManagedMediaSource`, it creates [ManagedSourceBuffer](Web-API-ManagedSourceBuffer--088d908fcb.md) objects (instead of [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) objects), which fire [bufferedchange](https://developer.mozilla.org/en-US/docs/Web/API/ManagedSourceBuffer/bufferedchange_event) events to notify the application when buffered ranges are modified by the user agent.

> [!NOTE]
> On Safari, `ManagedMediaSource` only activates when remote playback is explicitly disabled on the media element (by setting [HTMLMediaElement.disableRemotePlayback](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/disableRemotePlayback) to `true`), or when an AirPlay source alternative is provided (for example, an HLS [source](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md) element). Without either of these, the [sourceopen](https://developer.mozilla.org/en-US/docs/Web/API/MediaSource/sourceopen_event) event will not fire.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ManagedMediaSource)

## Constructor

- [ManagedMediaSource()](https://developer.mozilla.org/en-US/docs/Web/API/ManagedMediaSource/ManagedMediaSource) *[experimental]*
  - : Creates and returns a new `ManagedMediaSource` object instance with no associated source buffers.

## Instance properties

_Also inherits properties from its parent interface, [MediaSource](Web-API-MediaSource--4eaee48aa6.md)._

- [ManagedMediaSource.streaming](https://developer.mozilla.org/en-US/docs/Web/API/ManagedMediaSource/streaming) *[read-only]* *[experimental]*
  - : A boolean indicating whether the `ManagedMediaSource` object is currently streaming. When `true`, the application should actively fetch and append media data. When `false`, the application can stop fetching new data.

## Instance methods

_Inherits methods from its parent interface, [MediaSource](Web-API-MediaSource--4eaee48aa6.md)._

## Events

_Also inherits events from its parent interface, [MediaSource](Web-API-MediaSource--4eaee48aa6.md)._

- [startstreaming](https://developer.mozilla.org/en-US/docs/Web/API/ManagedMediaSource/startstreaming_event) *[experimental]*
  - : Fired when the `ManagedMediaSource`'s [streaming](https://developer.mozilla.org/en-US/docs/Web/API/ManagedMediaSource/streaming) property changes from `false` to `true`, meaning the media source has started streaming.
- [endstreaming](https://developer.mozilla.org/en-US/docs/Web/API/ManagedMediaSource/endstreaming_event) *[experimental]*
  - : Fired when the `ManagedMediaSource`'s [streaming](https://developer.mozilla.org/en-US/docs/Web/API/ManagedMediaSource/streaming) property changes from `true` to `false`, meaning the media source has stopped streaming.

## Examples

### Setting up a managed media source

The following example sets up a `ManagedMediaSource`, connects it to a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element, and listens for the [startstreaming](https://developer.mozilla.org/en-US/docs/Web/API/ManagedMediaSource/startstreaming_event) and [endstreaming](https://developer.mozilla.org/en-US/docs/Web/API/ManagedMediaSource/endstreaming_event) events to control when media data is fetched. [bufferedchange](https://developer.mozilla.org/en-US/docs/Web/API/ManagedSourceBuffer/bufferedchange_event) events are logged below the video.

```js
const videoUrl =
  "https://mdn.github.io/shared-assets/videos/flower-fragmented.mp4";
const mediaType = 'video/mp4; codecs="avc1.64001F, mp4a.40.2"';
const video = document.querySelector("video");

if (!window.ManagedMediaSource?.isTypeSupported(mediaType)) {
  console.log("ManagedMediaSource is not supported in this browser.");
} else {
  const source = new ManagedMediaSource();
  video.disableRemotePlayback = true;
  video.src = URL.createObjectURL(source);

  source.addEventListener("sourceopen", () => {
    const sourceBuffer = source.addSourceBuffer(mediaType);

    sourceBuffer.addEventListener("bufferedchange", (event) => {
      for (let i = 0; i < event.addedRanges.length; i++) {
        console.log(
          `Buffered: ${event.addedRanges.start(i).toFixed(2)}s – ${event.addedRanges.end(i).toFixed(2)}s`,
        );
      }
    });

    source.addEventListener("startstreaming", async () => {
      console.log("startstreaming — fetching media data…");
      const response = await fetch(videoUrl);
      const data = await response.arrayBuffer();
      sourceBuffer.appendBuffer(data);
    });

    source.addEventListener("endstreaming", () => {
      console.log("endstreaming — enough data buffered");
    });
  });
}
```

[Interactive GitHub sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ManagedMediaSource)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ManagedMediaSource)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ManagedMediaSource)

## See also

- [MediaSource](Web-API-MediaSource--4eaee48aa6.md)
- [ManagedSourceBuffer](Web-API-ManagedSourceBuffer--088d908fcb.md)
- [BufferedChangeEvent](Web-API-BufferedChangeEvent-BufferedChangeEvent--57fe527cdf.md)
- [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md)
