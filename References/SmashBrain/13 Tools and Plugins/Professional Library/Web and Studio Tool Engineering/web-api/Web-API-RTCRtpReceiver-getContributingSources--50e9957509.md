---
title: 'MDN — RTCRtpReceiver: getContributingSources() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/getContributingSources
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 641dff1b7f905674584d6ff8829482e90352551c447b4bb48ab193f95d6d7085
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 275
---

# MDN — RTCRtpReceiver: getContributingSources() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/getContributingSources) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpreceiver/getcontributingsources/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpreceiver/getcontributingsources/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCRtpReceiver.getContributingSources`

## Reference text

The **`getContributingSources()`** method of the [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) interface returns an array of objects, each corresponding to one CSRC (contributing source) identifier received by the current `RTCRtpReceiver` in the last ten seconds.

## Syntax

```js-nolint
getContributingSources()
```

### Parameters

None.

### Return value

An array of objects, each describing one of the contributing sources that provided data to the incoming stream in the past ten seconds.
These objects contain the following properties:

- `audioLevel` *[optional]*
  - : A floating-point value between 0.0 and 1.0 specifying the audio level contained in the last RTP packet played from the contributing source.

    The value is on a linear scale and is defined in units of dBov, or decibels (overload).
    This is the amplitude relative to the point at which clipping of the audio begins to occur.
    A value of 1.0 represents 0 dBov (maximum volume), a value of 0.0 represents silence, and a value of 0.5 represents approximately 6 dB SPL (decibels of sound pressure level) change in the sound pressure level from 0 dBov.

    If this property is not present then no volume level was provided by the source.

- `rtpTimestamp` *[optional]*
  - : The RTP timestamp (an integer [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md)) of the media.
    This source-generated timestamp indicates the time at which the media in this packet, scheduled for play out at the time indicated by `timestamp`, was initially sampled or generated.
    It may be useful for sequencing and synchronization purposes.

- `source` *[optional]*
  - : A positive integer value specifying the CSRC identifier of the contributing source.
    This uniquely identifies the source of the particular stream RTP packets.

- `timestamp` *[optional]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the most recent time at which a frame originating from this source was delivered to the receiver's [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/getContributingSources)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/getContributingSources)
