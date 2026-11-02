---
title: 'MDN — RTCRtpReceiver: getSynchronizationSources() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/getSynchronizationSources
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1a6d0232f048b6525ed5630b7250b6450ea8eb7b0aa7d3d0ed4f5ad2022f5e1b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 267
---

# MDN — RTCRtpReceiver: getSynchronizationSources() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/getSynchronizationSources) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpreceiver/getsynchronizationsources/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpreceiver/getsynchronizationsources/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCRtpReceiver.getSynchronizationSources`

## Reference text

The **`getSynchronizationSources()`** method of the [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) interface returns an array of objects, each corresponding to one SSRC (synchronization source) identifier received by the current `RTCRtpReceiver` in the last ten seconds.

## Syntax

```js-nolint
getSynchronizationSources()
```

### Parameters

None.

### Return value

An array of objects, each describing one of the synchronization sources that provided data to the incoming stream in the past ten seconds.
These objects contain the following properties:

- `audioLevel`
  - : A floating-point value between 0.0 and 1.0 specifying the audio level contained in the last RTP packet played from the synchronization source.

    The value is on a linear scale and is defined in units of dBov, or decibels (overload).
    This is the amplitude relative to the point at which clipping of the audio begins to occur.
    A value of 1.0 represents 0 dBov (maximum volume), a value of 0.0 represents silence, and a value of 0.5 represents approximately 6 dB SPL (decibels of sound pressure level) change in the sound pressure level from 0 dBov.

    This value is required and always present.

- `rtpTimestamp` *[optional]*
  - : The RTP timestamp (an integer [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md)) of the media.
    This source-generated timestamp indicates the time at which the media in this packet, scheduled for play out at the time indicated by `timestamp`, was initially sampled or generated.
    It may be useful for sequencing and synchronization purposes.

- `source` *[optional]*
  - : A positive integer value specifying the SSRC identifier of the synchronization source.
    This uniquely identifies the source of the particular stream RTP packets.

- `timestamp` *[optional]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the most recent time at which a frame originating from this source was delivered to the receiver's [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/getSynchronizationSources)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/getSynchronizationSources)
