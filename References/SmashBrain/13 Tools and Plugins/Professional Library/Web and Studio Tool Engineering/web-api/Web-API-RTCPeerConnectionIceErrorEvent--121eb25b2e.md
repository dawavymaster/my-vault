---
title: MDN — RTCPeerConnectionIceErrorEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceErrorEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4d7ddb55fd1336cf97ea7224d7da9a5c23e9b75be611b8a53b4e7cb42b79fcdd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 292
---

# MDN — RTCPeerConnectionIceErrorEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [Event](Web-API-Event--dafe6b375e.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: icecandidateerror event](Web-API-RTCPeerConnection-icecandidateerror_event--f328c06821.md) · [RTCPeerConnectionIceErrorEvent: RTCPeerConnectionIceErrorEvent() constructor](Web-API-RTCPeerConnectionIceErrorEvent-RTCPeerConnectionIceErrorE--3935bc83ee.md) · [RTCPeerConnectionIceErrorEvent: address property](Web-API-RTCPeerConnectionIceErrorEvent-address--a8d03b00f3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceErrorEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnectioniceerrorevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnectioniceerrorevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCPeerConnectionIceErrorEvent`

## Reference text

The **`RTCPeerConnectionIceErrorEvent`** interface of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md) describes an error that occurred while handling [ICE](../glossary/Glossary-ICE--30f30bdbea.md) negotiation through a [STUN](https://developer.mozilla.org/en-US/docs/Glossary/STUN) or [TURN](https://developer.mozilla.org/en-US/docs/Glossary/TURN) server.

It inherits from the [Event](Web-API-Event--dafe6b375e.md) interface, adding details that are relevant to errors in ICE negotiations.

The [icecandidateerror](Web-API-RTCPeerConnection-icecandidateerror_event--f328c06821.md) event fired at [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) is an instance of this object.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceErrorEvent)

## Constructor

- [RTCPeerConnectionIceErrorEvent()](Web-API-RTCPeerConnectionIceErrorEvent-RTCPeerConnectionIceErrorE--3935bc83ee.md)
  - : Creates and returns a new `RTCPeerConnectionIceErrorEvent` object, with its `type` and other properties initialized as specified in the parameters.
    You will not normally create an object of this type yourself.

## Instance properties

_The `RTCPeerConnectionIceErrorEvent` interface includes the properties found on the [Event](Web-API-Event--dafe6b375e.md) interface, as well as the following properties:_

- [address](Web-API-RTCPeerConnectionIceErrorEvent-address--a8d03b00f3.md) *[read-only]*
  - : A string providing the local IP address used to communicate with the [STUN](https://developer.mozilla.org/en-US/docs/Glossary/STUN) or [TURN](https://developer.mozilla.org/en-US/docs/Glossary/TURN) server being used to negotiate the connection, or `null` if the local IP address has not yet been exposed as part of a local ICE candidate.
- [errorCode](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceErrorEvent/errorCode) *[read-only]*
  - : A positive integer value stating the numeric [STUN error code](https://www.iana.org/assignments/stun-parameters#stun-parameters-6) returned by the STUN or TURN server, or 701 if no host candidate can reach the server.
- [errorText](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceErrorEvent/errorText) *[read-only]*
  - : A string containing the STUN reason text returned by the STUN or TURN server, or a browser-specific string explaining why communication with the server could not be established.
- [port](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceErrorEvent/port) *[read-only]*
  - : A positive integer value giving the port number over which communication with the STUN or TURN server is taking place, using the IP address given in [`address`](Web-API-RTCPeerConnectionIceErrorEvent-address--a8d03b00f3.md).
    This is `null` if the connection hasn't been established (that is, if `address` is `null`).
- [url](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceErrorEvent/url) *[read-only]*
  - : A string indicating the URL of the STUN or TURN server with which the error occurred.

## Instance methods

_`RTCPeerConnectionIceErrorEvent` has no methods other than any provided by the parent interface, [Event](Web-API-Event--dafe6b375e.md)._

## Examples

See [Examples](Web-API-RTCPeerConnection-icecandidateerror_event--f328c06821.md) in [icecandidateerror](Web-API-RTCPeerConnection-icecandidateerror_event--f328c06821.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceErrorEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceErrorEvent)
