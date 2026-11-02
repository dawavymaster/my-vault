---
title: 'MDN — RTCRtpSender: setStreams() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/setStreams
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9fd2360b45848ce5b15322f466ec9f4b55285a1519e4f1fc030418f4f2a78853
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 189
---

# MDN — RTCRtpSender: setStreams() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: getSenders() method](Web-API-RTCPeerConnection-getSenders--4ea4448812.md) · [RTCPeerConnection: negotiationneeded event](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md) · [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/setStreams) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpsender/setstreams/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpsender/setstreams/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCRtpSender.setStreams`

## Reference text

The [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) method **`setStreams()`** associates the sender's [track](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/track) with the specified [MediaStream](Web-API-MediaStream--61019d13ad.md) objects.

## Syntax

```js-nolint
setStreams()
setStreams(mediaStream1)
setStreams(mediaStream1, mediaStream2)
setStreams(mediaStream1, mediaStream2, /* …, */ mediaStreamN)
```

### Parameters

- `mediaStreamN` *[optional]*
  - : An arbitrary number of [MediaStream](Web-API-MediaStream--61019d13ad.md) objects specified as arguments, that identify the streams to which the `RTCRtpSender`'s [track](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/track) belongs.
    If this parameter isn't specified, no new streams will be associated with the track.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the sender's connection is closed.

## Description

`setStreams()` is purely additive. It doesn't remove the track from any streams; it adds it to new ones.
If you specify streams to which the track already belongs, that stream is unaffected.

Once the track has been added to all of the streams, renegotiation of the connection will be triggered by the [negotiationneeded](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md) event being dispatched to the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) to which the sender belongs.

## Examples

This example adds all of an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)'s tracks to the specified stream.

```js
function addTracksToStream(stream) {
  let senders = pc.getSenders();

  senders.forEach((sender) => {
    if (sender.track && sender.transport.state === connected) {
      sender.setStreams(stream);
    }
  });
}
```

After calling the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) method [getSenders()](Web-API-RTCPeerConnection-getSenders--4ea4448812.md) to get the list of the connection's senders, the `addTracksToStream()` function iterates over the list.
For each sender, if the sender's track is non-null and its transport's state is `connected`, we call `setStreams()` to add the track to the `stream` specified.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/setStreams)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/setStreams)
