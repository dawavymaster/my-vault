---
title: 'MDN — RTCRtpSender: replaceTrack() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/replaceTrack
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4b7a5033de48148aa608bf9ea9f4cfe02ed5aaaa451554096f37277124645a34
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 429
---

# MDN — RTCRtpSender: replaceTrack() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/replaceTrack) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpsender/replacetrack/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpsender/replacetrack/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCRtpSender.replaceTrack`

## Reference text

The [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) method
**`replaceTrack()`** replaces the track currently being used
as the sender's source with a new [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md).

The new
track must be of the same media kind (audio, video, etc.) and switching the track should
not require negotiation.

Among the use cases for `replaceTrack()` is the common need to switch
between the rear- and front-facing cameras on a phone. With `replaceTrack()`,
you can have a track object for each camera and switch between the two as needed. See
the example [switching video cameras](#switching_video_cameras) below.

## Syntax

```js-nolint
replaceTrack(newTrack)
```

### Parameters

- `newTrack` *[optional]*
  - : A [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) specifying the track with which to replace the
    `RTCRtpSender`'s current source track. The new track's
    [kind](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/kind) must be the same as the current track's,
    or the replace track request will fail.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which is fulfilled once the track has been successfully
replaced. The promise is rejected if the track cannot be replaced for any reason; this
is commonly because the change would require renegotiation of the codec, which is not
allowed (see [Things that require negotiation](#things_that_require_negotiation)).

If `newTrack` was omitted or was `null`,
`replaceTrack()` stops the sender. No negotiation is required in this case.

When the promise is fulfilled, the fulfillment handler receives a value of
`undefined`.

### Exceptions

If the returned promise is rejected, one of the following exceptions is provided to the
rejection handler:

- `InvalidModificationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if replacing the `RTCRtpSender`'s current track with the new one
    would require negotiation.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if the track on which this method was called is stopped rather than running.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Returned if the new track's `kind` doesn't match the original track.

## Usage notes

### Things that require negotiation

Most track replacements can be done without renegotiation. In fact, even changes that seem huge
can be done without requiring negotiation. However, some changes may require
negotiation and thus fail `replaceTrack()`:

- The new track has a resolution which is outside the bounds of the dimensions negotiated with the peer;
  however, most browser end points allow resolution changes.
- The new track's frame rate is high enough to cause the codec's block rate to be
  exceeded.
- The new track is a video track and its raw or pre-encoded state differs from that of
  the original track.
- The new track is an audio track with a different number of channels from the
  original.
- Media sources that have built-in encoders — such as hardware encoders — may not be
  able to provide the negotiated codec. Software sources may not implement the
  negotiated codec.

## Examples

### Switching video cameras

```js
const localConnection = new RTCPeerConnection();
const remoteConnection = new RTCPeerConnection();
// Configuring these to use the WebRTC API can be explored at
// https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API/Simple_RTCDataChannel_sample
const connections = [localConnection, remoteConnection];
function setCamera(selectedCamera) {
  navigator.mediaDevices
    .getUserMedia({
      video: {
        deviceId: {
          exact: selectedCamera,
        },
      },
    })
    .then((stream) => {
      const [videoTrack] = stream.getVideoTracks();
      connections.forEach((pc) => {
        const sender = pc
          .getSenders()
          .find((s) => s.track.kind === videoTrack.kind);
        console.log("Found sender:", sender);
        sender.replaceTrack(videoTrack);
      });
    })
    .catch((err) => {
      console.error(`Error happened: ${err}`);
    });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/replaceTrack)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/replaceTrack)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
