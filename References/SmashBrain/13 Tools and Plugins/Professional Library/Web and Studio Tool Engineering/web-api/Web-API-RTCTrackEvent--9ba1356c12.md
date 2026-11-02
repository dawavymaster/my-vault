---
title: MDN — RTCTrackEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCTrackEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 438e3ec03038d1e7d046648c28b5846c19df2de0b194ffbfc3aa5ca52c7fccb6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 378
---

# MDN — RTCTrackEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLMediaElement: srcObject property](Web-API-HTMLMediaElement-srcObject--9aec70883e.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCTrackEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtctrackevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtctrackevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCTrackEvent`

## Reference text

The [WebRTC API](Web-API-WebRTC_API--69874c4967.md) interface **`RTCTrackEvent`** represents the [track](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/track_event) event, which is sent when a new [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) is added to an [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) which is part of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).

The target is the `RTCPeerConnection` object to which the track is being added.

This event is sent by the WebRTC layer to the website or application, so you will not typically need to instantiate an `RTCTrackEvent` yourself.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCTrackEvent)

## Constructor

- [RTCTrackEvent()](Web-API-RTCTrackEvent-RTCTrackEvent--62ae26d7ec.md)
  - : Creates and returns a new `RTCTrackEvent` object. You will probably not need to create new track events yourself, since they're typically created by the WebRTC infrastructure and sent to the connection's [ontrack](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/track_event) event handler.

## Instance properties

_Since `RTCTrackEvent` is based on [Event](Web-API-Event--dafe6b375e.md), its properties are also available._

- [receiver](https://developer.mozilla.org/en-US/docs/Web/API/RTCTrackEvent/receiver) *[read-only]*
  - : The [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) used by the track that's been added to the `RTCPeerConnection`.
- [streams](https://developer.mozilla.org/en-US/docs/Web/API/RTCTrackEvent/streams) *[read-only]* *[optional]*
  - : An array of [MediaStream](Web-API-MediaStream--61019d13ad.md) objects, each representing one of the media streams to which the added [track](https://developer.mozilla.org/en-US/docs/Web/API/RTCTrackEvent/track) belongs. By default, the array is empty, indicating a streamless track.
- [track](https://developer.mozilla.org/en-US/docs/Web/API/RTCTrackEvent/track) *[read-only]*
  - : The [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) which has been added to the connection.
- [transceiver](https://developer.mozilla.org/en-US/docs/Web/API/RTCTrackEvent/transceiver) *[read-only]*
  - : The [RTCRtpTransceiver](Web-API-RTCRtpTransceiver--f1e27d90c7.md) being used by the new track.

## Track event types

There is only one type of track event.

### `track`

The [track](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/track_event) event is sent to the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) when a new track has been added to the connection. By the time the `track` event is delivered to the `RTCPeerConnection`'s [ontrack](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/track_event) handler, the new media has completed its negotiation for a specific [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) (which is specified by the event's [receiver](https://developer.mozilla.org/en-US/docs/Web/API/RTCTrackEvent/receiver) property).

In addition, the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) specified by the receiver's [track](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/track) is the same one specified by the event's [track](https://developer.mozilla.org/en-US/docs/Web/API/RTCTrackEvent/track), and the track has been added to any associated remote [MediaStream](Web-API-MediaStream--61019d13ad.md) objects.

You can add a `track` event listener to be notified when the new track is available so that you can, for example, attach its media to a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element, using either [RTCPeerConnection.addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or the `ontrack` event handler property.

> [!NOTE]
> It may be helpful to keep in mind that you receive the `track` event when a new inbound track has been added to your connection, and you call [addTrack()](Web-API-RTCPeerConnection-addTrack--e62c53e13c.md) to add a track to the far end of the connection, thereby triggering a `track` event on the remote peer.

## Example

This simple example creates an event listener for the [track](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/track_event) event which sets the [srcObject](Web-API-HTMLMediaElement-srcObject--9aec70883e.md) of the [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element with the ID `video-box` to the first stream in the list passed in the event's [streams](https://developer.mozilla.org/en-US/docs/Web/API/RTCTrackEvent/streams) array.

```js
peerConnection.addEventListener("track", (e) => {
  let videoElement = document.getElementById("video-box");
  videoElement.srcObject = e.streams[0];
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCTrackEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCTrackEvent)
