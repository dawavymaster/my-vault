---
title: 'MDN — HTMLMediaElement: captureStream() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/captureStream
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: eafbc063f9e6a08282ef9c43bbfee490f5818d0ad5981b54386cffa9b3e132a7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 187
---

# MDN — HTMLMediaElement: captureStream() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLCanvasElement: captureStream() method](Web-API-HTMLCanvasElement-captureStream--59bbd1eb27.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [MediaStream Recording API](Web-API-MediaStream_Recording_API--de99f33d53.md) · [Recording a media element](Web-API-MediaStream_Recording_API-Recording_a_media_element--057a7731ed.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/captureStream) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/capturestream/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/capturestream/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLMediaElement.captureStream`

## Reference text

The **`captureStream()`** method of the [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) interface returns a [MediaStream](Web-API-MediaStream--61019d13ad.md) object that streams a real-time capture of the content being rendered in the media element.

This can be used, for example, as a source for a [WebRTC](Web-API-WebRTC_API--69874c4967.md) [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).

## Syntax

```js-nolint
captureStream()
```

### Parameters

None.

### Return value

A [MediaStream](Web-API-MediaStream--61019d13ad.md) object which can be used as a source for audio and/or video data by other media processing code, or as a source for [WebRTC](https://developer.mozilla.org/en-US/docs/Glossary/WebRTC).

## Examples

### Basic usage

In this example, an event handler is established so that clicking a button starts capturing the contents of a media element with the ID `"playback"` into a [MediaStream](Web-API-MediaStream--61019d13ad.md).
The stream can then be used for other purposes, such as a WebRTC stream to share prerecorded videos with another person during a video call.

```js
document.querySelector(".playAndRecord").addEventListener("click", () => {
  const playbackElement = document.getElementById("playback");
  const captureStream = playbackElement.captureStream();
  playbackElement.play();
});
```

See [Recording a media element](Web-API-MediaStream_Recording_API-Recording_a_media_element--057a7731ed.md) for a longer and more intricate example and explanation.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/captureStream)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/captureStream)

## See also

- [Recording a media element](Web-API-MediaStream_Recording_API-Recording_a_media_element--057a7731ed.md)
- [MediaStream Recording API](Web-API-MediaStream_Recording_API--de99f33d53.md)
- [HTMLCanvasElement.captureStream()](Web-API-HTMLCanvasElement-captureStream--59bbd1eb27.md)
- [MediaStream](Web-API-MediaStream--61019d13ad.md)
- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
