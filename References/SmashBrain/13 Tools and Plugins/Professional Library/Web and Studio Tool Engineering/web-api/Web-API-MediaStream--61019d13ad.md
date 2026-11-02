---
title: MDN — MediaStream
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaStream
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a33682273530f5018d33f8d63f2249b0bb61be8f7f53ce9a5be3c3146dd450e5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 415
---

# MDN — MediaStream

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [HTMLCanvasElement: captureStream() method](Web-API-HTMLCanvasElement-captureStream--59bbd1eb27.md) · [HTMLMediaElement: captureStream() method](Web-API-HTMLMediaElement-captureStream--3e74a9fdd3.md) · [MediaDevices: getDisplayMedia() method](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) · [MediaStream: getAudioTracks() method](Web-API-MediaStream-getAudioTracks--a213dcd1de.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastream/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastream/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MediaStream`

## Reference text

The **`MediaStream`** interface of the [Media Capture and Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Media%20Capture%20and%20Streams%20API) represents a stream of media content. A stream consists of several **tracks**, such as video or audio tracks. Each track is specified as an instance of [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md).

You can obtain a `MediaStream` object either by using the constructor or by calling functions such as [MediaDevices.getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md), [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md), or [HTMLCanvasElement.captureStream()](Web-API-HTMLCanvasElement-captureStream--59bbd1eb27.md) and [HTMLMediaElement.captureStream()](Web-API-HTMLMediaElement-captureStream--3e74a9fdd3.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream)

## Constructor

- [MediaStream()](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/MediaStream)
  - : Creates and returns a new `MediaStream` object. You can create an empty stream, a stream which is based upon an existing stream, or a stream that contains a specified list of tracks (specified as an array of [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) objects).

## Instance properties

_This interface inherits properties from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [MediaStream.active](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/active) *[read-only]*
  - : A Boolean value that returns `true` if the `MediaStream` is active, or `false` otherwise.
- [MediaStream.id](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/id) *[read-only]*
  - : A string containing a 36-character universally unique identifier ([UUID](https://developer.mozilla.org/en-US/docs/Glossary/UUID)) for the object.

## Instance methods

_This interface inherits methods from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [MediaStream.addTrack()](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/addTrack)
  - : Stores a copy of the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) given as argument. If the track has already been added to the `MediaStream` object, nothing happens.
- [MediaStream.clone()](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/clone)
  - : Returns a clone of the `MediaStream` object. The clone will, however, have a unique value for [id](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/id).
- [MediaStream.getAudioTracks()](Web-API-MediaStream-getAudioTracks--a213dcd1de.md)
  - : Returns a list of the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) objects stored in the `MediaStream` object that have their `kind` attribute set to `audio`. The order is not defined, and may not only vary from one browser to another, but also from one call to another.
- [MediaStream.getTrackById()](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/getTrackById)
  - : Returns the track whose ID corresponds to the one given in parameters, `trackId`. If no parameter is given, or if no track with that ID does exist, it returns `null`. If several tracks have the same ID, it returns the first one.
- [MediaStream.getTracks()](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/getTracks)
  - : Returns a list of all [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) objects stored in the `MediaStream` object, regardless of the value of the `kind` attribute. The order is not defined, and may not only vary from one browser to another, but also from one call to another.
- [MediaStream.getVideoTracks()](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/getVideoTracks)
  - : Returns a list of the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) objects stored in the `MediaStream` object that have their `kind` attribute set to `"video"`. The order is not defined, and may not only vary from one browser to another, but also from one call to another.
- [MediaStream.removeTrack()](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/removeTrack)
  - : Removes the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) given as argument. If the track is not part of the `MediaStream` object, nothing happens.

## Events

- [addtrack](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/addtrack_event)
  - : Fired when a new [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) object is added.
- [removetrack](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/removetrack_event)
  - : Fired when a [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) object has been removed.
- [active](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/active_event) [Upstream template: Non-standard_Inline]
  - : Fired when the MediaStream is activated.
- [inactive](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/inactive_event) [Upstream template: Non-standard_Inline]
  - : Fired when the MediaStream is inactivated.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream)

## See also

- [Using the MediaStream Recording API](Web-API-MediaStream_Recording_API-Using_the_MediaStream_Recording--522a5469d3.md)
- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)
- [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)
