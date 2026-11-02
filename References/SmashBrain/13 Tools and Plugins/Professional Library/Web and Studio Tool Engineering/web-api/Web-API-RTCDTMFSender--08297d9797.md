---
title: MDN — RTCDTMFSender
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8da29fe95c38825c57ed9ab89cde254e0aec8c330c46303a702b25b523de91e5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 305
---

# MDN — RTCDTMFSender

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [RTCDTMFSender: insertDTMF() method](Web-API-RTCDTMFSender-insertDTMF--9acadd3974.md) · [RTCDTMFSender: toneBuffer property](Web-API-RTCDTMFSender-toneBuffer--4c858b9d0e.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) · [RTCRtpSender: dtmf property](Web-API-RTCRtpSender-dtmf--781a9a1b5e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdtmfsender/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdtmfsender/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCDTMFSender`

## Reference text

The **`RTCDTMFSender`** interface provides a mechanism for transmitting [DTMF](https://developer.mozilla.org/en-US/docs/Glossary/DTMF) codes on a [WebRTC](Web-API-WebRTC_API--69874c4967.md) [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md). You gain access to the connection's `RTCDTMFSender` through the [RTCRtpSender.dtmf](Web-API-RTCRtpSender-dtmf--781a9a1b5e.md) property on the audio track you wish to send DTMF with.

The primary purpose for WebRTC's DTMF support is to allow WebRTC-based communication clients to be connected to a [public-switched telephone network (PSTN)](https://en.wikipedia.org/wiki/Public_switched_telephone_network) or other legacy telephone service, including extant voice over IP (VoIP) services. For that reason, DTMF can't be used between two WebRTC-based devices, because there is no mechanism provided by WebRTC for receiving DTMF codes.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender)

## Instance properties

- [RTCDTMFSender.canInsertDTMF](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender/canInsertDTMF) *[read-only]*
  - : A boolean value which is `true` if the `RTCDTMFSender` is capable of sending DTMF tones, or `false` if it is not.

- [RTCDTMFSender.toneBuffer](Web-API-RTCDTMFSender-toneBuffer--4c858b9d0e.md) *[read-only]*
  - : A string which contains the list of DTMF tones currently in the queue to be transmitted (tones which have already been played are no longer included in the string). See [toneBuffer](Web-API-RTCDTMFSender-toneBuffer--4c858b9d0e.md) for details on the format of the tone buffer.

## Instance methods

- [RTCDTMFSender.insertDTMF()](Web-API-RTCDTMFSender-insertDTMF--9acadd3974.md)
  - : Given a string describing a set of DTMF codes and, optionally, the duration of and inter-tone gap between the tones, `insertDTMF()` starts sending the specified tones. Calling `insertDTMF()` replaces any already-pending tones from the `toneBuffer`. You can abort sending queued tones by specifying an empty string (`""`) as the set of tones to play.

## Events

Listen to these events using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface.

- [tonechange](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender/tonechange_event)
  - : The `tonechange` event is sent to the `RTCDTMFSender` instance's event handler to indicate that a tone has either started or stopped playing.

## Example

See the article [Using DTMF with WebRTC](Web-API-WebRTC_API-Using_DTMF--677c8de1dd.md) for a full example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Using DTMF with WebRTC](Web-API-WebRTC_API-Using_DTMF--677c8de1dd.md)
- [RTCRtpSender.dtmf](Web-API-RTCRtpSender-dtmf--781a9a1b5e.md)
- [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)
- [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)
