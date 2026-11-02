---
title: 'MDN — MediaStreamTrack: stop() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/stop
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9ea617df0f63a83f8bb4afb7e4e585f810f0c198bac5cf6680df7feb67edcbfc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 230
---

# MDN — MediaStreamTrack: stop() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMediaElement: srcObject property](Web-API-HTMLMediaElement-srcObject--9aec70883e.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [MediaStreamTrack: ended event](Web-API-MediaStreamTrack-ended_event--62c4ef1927.md) · [`<video>` HTML video embed element](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) · [Array.prototype.forEach()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-forEach--3ca3c56218.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/stop) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamtrack/stop/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamtrack/stop/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.MediaStreamTrack.stop`

## Reference text

The **`stop()`** method of the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) interface stops the track.

## Syntax

```js-nolint
stop()
```

### Parameters

None.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Description

Calling `stop()` tells the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) that the track's
source—whatever that source may be, including files, network streams, or a local camera
or microphone—is no longer needed by the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md). Since multiple
tracks may use the same source (for example, if two tabs are using the device's
microphone), the source itself isn't necessarily immediately stopped. It is instead
disassociated from the track and the track object is stopped. Once no media tracks are
using the source, the source may actually be completely stopped.

Immediately after calling `stop()`, the
[readyState](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/readyState) property is set to
`ended`. Note that the [`ended`](Web-API-MediaStreamTrack-ended_event--62c4ef1927.md) event will not be fired in this situation.

## Examples

### Stopping a video stream

In this example, we see a function which stops a streamed video by calling
`stop()` on every track on a given [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md).

```js
function stopStreamedVideo(videoElem) {
  const stream = videoElem.srcObject;
  const tracks = stream.getTracks();

  tracks.forEach((track) => {
    track.stop();
  });

  videoElem.srcObject = null;
}
```

This works by obtaining the video element's stream from its
[srcObject](Web-API-HTMLMediaElement-srcObject--9aec70883e.md) property. Then the stream's track
list is obtained by calling its [getTracks()](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/getTracks)
method. From there, all that remains to do is to iterate over the track list using
[forEach()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-forEach--3ca3c56218.md) and calling each track's `stop()`
method.

Finally, `srcObject` is set to `null` to sever the link to the
[MediaStream](Web-API-MediaStream--61019d13ad.md) object so it can be released.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/stop)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/stop)

## See also

- [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md), the interface it belongs to.
- [MediaStreamTrack.readyState](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/readyState)
- [ended](Web-API-MediaStreamTrack-ended_event--62c4ef1927.md)
