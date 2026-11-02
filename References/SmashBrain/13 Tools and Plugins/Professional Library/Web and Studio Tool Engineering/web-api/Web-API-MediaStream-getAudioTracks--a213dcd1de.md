---
title: 'MDN — MediaStream: getAudioTracks() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/getAudioTracks
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2daac289a94780b52037f6f66a184ce196140b8ad4ee6f597e6d85268a0f2618
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 162
---

# MDN — MediaStream: getAudioTracks() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [`<video>` HTML video embed element](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/getAudioTracks) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastream/getaudiotracks/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastream/getaudiotracks/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.MediaStream.getAudioTracks`

## Reference text

The **`getAudioTracks()`** method of the
[MediaStream](Web-API-MediaStream--61019d13ad.md) interface returns a sequence that represents all the
[MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) objects in this
stream's [track set](https://w3c.github.io/mediacapture-main/#dfn-track-set) where [MediaStreamTrack.kind](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/kind)
is `audio`.

## Syntax

```js-nolint
getAudioTracks()
```

### Parameters

None.

### Return value

An array of [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) objects, one for each audio track contained
in the stream. Audio tracks are those tracks whose [kind](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/kind)
property is `audio`. The array is empty if the stream contains no
audio tracks.

> [!NOTE]
> The order of the returned tracks is not defined by the
> specification and may, in fact, change from one call to `getAudioTracks()`
> to the next.

Early versions of this API included a special `AudioStreamTrack` interface
which was used as the type for each entry in the list of audio streams; however, this
has since been merged into the main [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) interface.

## Examples

This example gets a webcam's audio and video in a stream using
[getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md), attaches the stream to a
[video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element, then sets a timer that, upon expiring, will stop the
first audio track found on the stream.

```js
navigator.mediaDevices
  .getUserMedia({ audio: true, video: true })
  .then((mediaStream) => {
    document.querySelector("video").srcObject = mediaStream;
    // Stop the audio stream after 5 seconds
    setTimeout(() => {
      const tracks = mediaStream.getAudioTracks();
      tracks[0].stop();
    }, 5000);
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/getAudioTracks)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/getAudioTracks)
