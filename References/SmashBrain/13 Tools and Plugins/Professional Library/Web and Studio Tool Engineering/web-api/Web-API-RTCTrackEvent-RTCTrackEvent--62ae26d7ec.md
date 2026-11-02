---
title: 'MDN — RTCTrackEvent: RTCTrackEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCTrackEvent/RTCTrackEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1ddb60a651d824e31604e1ab6046fed890dedf3f6c6cd89ccef0f4c0ba1092f2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — RTCTrackEvent: RTCTrackEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) · [RTCRtpTransceiver](Web-API-RTCRtpTransceiver--f1e27d90c7.md) · [RTCTrackEvent](Web-API-RTCTrackEvent--9ba1356c12.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCTrackEvent/RTCTrackEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtctrackevent/rtctrackevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtctrackevent/rtctrackevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.RTCTrackEvent.RTCTrackEvent`

## Reference text

The **`RTCTrackEvent()`** constructor creates and returns a new [RTCTrackEvent](Web-API-RTCTrackEvent--9ba1356c12.md) object,
configured to describe the track which has been added to the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).

In general, you won't need to use this constructor, as `RTCTrackEvent`
objects are created by WebRTC and delivered to your `RTCPeerConnection`'s
[ontrack](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/track_event) event handler as appropriate.

## Syntax

```js-nolint
new RTCTrackEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers always set it to `track`.
- `options`
  - : An object that, _in addition of the properties defined in [Event()](https://developer.mozilla.org/en-US/docs/Web/API/Event/Event)_, can have the following properties:
    - `receiver`
      - : The [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) which is being used to receive the track's media.
    - `streams` *[optional]*
      - : An array of [MediaStream](Web-API-MediaStream--61019d13ad.md) objects representing each of the streams that comprise the event's corresponding track.
        It defaults to an empty array.
    - `track`
      - : The [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) the event is associated with.
    - `transceiver`
      - : The [RTCRtpTransceiver](Web-API-RTCRtpTransceiver--f1e27d90c7.md) associated with the event.

### Return value

A new [RTCTrackEvent](Web-API-RTCTrackEvent--9ba1356c12.md) describing a track which has been added to the
`RTCPeerConnection`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCTrackEvent/RTCTrackEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCTrackEvent/RTCTrackEvent)
