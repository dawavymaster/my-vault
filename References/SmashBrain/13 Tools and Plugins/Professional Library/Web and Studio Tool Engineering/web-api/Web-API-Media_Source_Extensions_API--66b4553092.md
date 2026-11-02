---
title: MDN — Media Source API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Media_Source_Extensions_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5853498709d4ae197891c78e01ebe0ad484a849aa1743d236a1c27b3e26d221a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 929
---

# MDN — Media Source API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BufferedChangeEvent: BufferedChangeEvent() constructor](Web-API-BufferedChangeEvent-BufferedChangeEvent--57fe527cdf.md) · [HTMLAudioElement](Web-API-HTMLAudioElement--ba4bf9c28f.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [HTMLMediaElement: srcObject property](Web-API-HTMLMediaElement-srcObject--9aec70883e.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) · [ManagedMediaSource](Web-API-ManagedMediaSource--7093fe5fc2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Media_Source_Extensions_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/media_source_extensions_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/media_source_extensions_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- spec-urls: `['https://w3c.github.io/media-source/', 'https://w3c.github.io/media-playback-quality/']`

## Reference text

[MDN DefaultAPISidebar — Media Source Extensions](https://developer.mozilla.org/en-US/docs/Web/API/Media_Source_Extensions_API)*[worker availability: see upstream page]*

The **Media Source API**, formally known as **Media Source Extensions** (**MSE**), provides functionality enabling plugin-free web-based streaming media. Using MSE, media streams can be created via JavaScript, and played using [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) and [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) elements.

## Concepts and usage

Playing video and audio has been available in web applications without plugins for a few years now, but the basic features offered have really only been useful for playing single whole tracks. We can't, for example, combine/split arraybuffers. Streaming media has up until recently been the domain of Flash, with technologies like Flash Media Server serving video streams using the RTMP protocol.

### The MSE standard

With Media Source Extensions (MSE), this is changing. MSE allows us to replace the usual single progressive `src` URI fed to media elements with a reference to a `MediaSource` object, which is a container for information like the ready state of the media for being played, and references to multiple `SourceBuffer` objects that represent the different chunks of media that make up the entire stream. MSE gives us finer-grained control over how much and how often content is fetched, and some control over memory usage details, such as when buffers are evicted. It lays the groundwork for adaptive bitrate streaming clients (such as those using DASH or HLS) to be built on its extensible API.

Creating assets that work with MSE in modern browsers is a laborious process, taking significant time, computing power, and energy. The usage of external utilities to massage the content into a suitable format is required. While browser support for the various media containers with MSE is spotty, usage of the H.264 video codec, AAC audio codec, and MP4 container format is a common baseline. MSE also provides an API for runtime detection of container and codec support.

If you do not require explicit control of video quality over time, the rate at which content is fetched, or the rate at which memory is evicted, then the [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) and [source](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md) tags may well be a simple and adequate solution.

### DASH

Dynamic Adaptive Streaming over HTTP (DASH) is a protocol for specifying how adaptive content should be fetched. It is effectively a layer built on top of MSE for building adaptive bitrate streaming clients. While there are other protocols available (such as HTTP Live Streaming (HLS)), DASH has the most platform support.

DASH moves lots of logic out of the network protocol and into the client-side application logic, using the simpler HTTP protocol to fetch files. Indeed, one can support DASH with a simple static file server, which is also great for CDNs. This is in direct contrast with previous streaming solutions that required expensive licenses for proprietary non-standard client/server protocol implementations.

The two most common use cases for DASH involve watching content "on demand" or "live." On demand allows a developer to take their time transcoding the assets into multiple resolutions of various quality.

Live profile content can introduce latency due to its transcoding and broadcasting, so DASH is not suitable for real-time communication like [WebRTC](Web-API-WebRTC_API--69874c4967.md) is. It can however support significantly more client connections than WebRTC.

There are numerous available free and open-source tools for transcoding content and preparing it for use with DASH, DASH file servers, and DASH client libraries written in JavaScript. The [DASH Adaptive Streaming for HTML video](Web-API-Media_Source_Extensions_API-DASH_Adaptive_Streaming--ebff37e7ee.md) article provides an example of how to use DASH with MSE.

### Availability in workers

Starting with Chrome 108, MSE features are available in dedicated [web workers](https://developer.mozilla.org/en-US/docs/Web/API/Web%20Workers%20API), which allows for improved performance when manipulating [MediaSource](Web-API-MediaSource--4eaee48aa6.md)s and [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md)s. To play back the media, the [MediaSource.handle](Web-API-MediaSource-handle--9506cdb326.md) property is used to get a reference to a [MediaSourceHandle](Web-API-MediaSourceHandle--a213206bfc.md) object, a proxy for the `MediaSource` that can be transferred back to the main thread and attached to a media element via its [HTMLMediaElement.srcObject](Web-API-HTMLMediaElement-srcObject--9aec70883e.md) property.

See [MSE-in-Workers Demo by Matt Wolenetz](https://wolenetz.github.io/mse-in-workers-demo/mse-in-workers-demo.html) for a live example.

## Interfaces

- [MediaSource](Web-API-MediaSource--4eaee48aa6.md)
  - : Represents a media source to be played via an [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) object.
- [MediaSourceHandle](Web-API-MediaSourceHandle--a213206bfc.md)
  - : A proxy for a [MediaSource](Web-API-MediaSource--4eaee48aa6.md) that can be transferred from a dedicated worker back to the main thread and attached to a media element via its [HTMLMediaElement.srcObject](Web-API-HTMLMediaElement-srcObject--9aec70883e.md) property.
- [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md)
  - : Represents a chunk of media to be passed into an [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) via a `MediaSource` object.
- [SourceBufferList](https://developer.mozilla.org/en-US/docs/Web/API/SourceBufferList)
  - : A simple container list for multiple `SourceBuffer` objects.
- [ManagedMediaSource](Web-API-ManagedMediaSource--7093fe5fc2.md)
  - : A [MediaSource](Web-API-MediaSource--4eaee48aa6.md) that actively manages its memory content. Unlike a regular `MediaSource`, a `ManagedMediaSource` can evict content from its source buffers at any time for reasons such as memory or hardware limitations.
- [ManagedSourceBuffer](Web-API-ManagedSourceBuffer--088d908fcb.md)
  - : A [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) created by a `ManagedMediaSource`. Fires [bufferedchange](https://developer.mozilla.org/en-US/docs/Web/API/ManagedSourceBuffer/bufferedchange_event) events to notify the application when buffered ranges are modified, including when the user agent evicts content.
- [BufferedChangeEvent](Web-API-BufferedChangeEvent-BufferedChangeEvent--57fe527cdf.md)
  - : The event object for the [bufferedchange](https://developer.mozilla.org/en-US/docs/Web/API/ManagedSourceBuffer/bufferedchange_event) event, which contains [TimeRanges](Web-API-TimeRanges--cc32094c79.md) representing the added and removed buffered ranges.
- [VideoPlaybackQuality](Web-API-VideoPlaybackQuality--03ef783027.md)
  - : Contains information about the quality of video being played by a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element, such as number of dropped or corrupted frames. Returned by the [HTMLVideoElement.getVideoPlaybackQuality()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/getVideoPlaybackQuality) method.

### Extensions to other interfaces

- [HTMLMediaElement.buffered](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/buffered)
  - : Returns a [TimeRanges](Web-API-TimeRanges--cc32094c79.md) object that indicates the ranges of the media source that the browser has buffered (if any) at the moment the `buffered` property is accessed.
- [HTMLMediaElement.seekable](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/seekable)
  - : Returns a [TimeRanges](Web-API-TimeRanges--cc32094c79.md) object that contains the time ranges that the user is able to seek to, if any.
- [HTMLMediaElement.srcObject](Web-API-HTMLMediaElement-srcObject--9aec70883e.md)
  - : A media provider object representing the media resource to play or that has played in the current `HTMLMediaElement`, or `null` if not assigned.
- [HTMLVideoElement.getVideoPlaybackQuality()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/getVideoPlaybackQuality)
  - : Returns a [VideoPlaybackQuality](Web-API-VideoPlaybackQuality--03ef783027.md) object for the currently played video.
- [AudioTrack.sourceBuffer](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrack/sourceBuffer), [VideoTrack.sourceBuffer](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrack/sourceBuffer), [TextTrack.sourceBuffer](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/sourceBuffer)
  - : Returns the [SourceBuffer](Web-API-SourceBuffer--70a5bbb861.md) that created the track in question.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Media_Source_Extensions_API)

## See also

- [Transcoding assets for Media Source Extensions](Web-API-Media_Source_Extensions_API-Transcoding_assets_for_MSE--6484a46f4b.md)
- Using MSE to create a basic streaming service (TBD)
- Using MPEG DASH to create a streaming application (TBD)
- The [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) and [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) elements.
- [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md), [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md), [HTMLAudioElement](Web-API-HTMLAudioElement--ba4bf9c28f.md).
