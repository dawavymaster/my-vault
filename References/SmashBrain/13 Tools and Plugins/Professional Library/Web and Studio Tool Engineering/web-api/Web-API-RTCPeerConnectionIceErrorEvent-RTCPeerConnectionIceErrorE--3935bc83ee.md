---
title: 'MDN — RTCPeerConnectionIceErrorEvent: RTCPeerConnectionIceErrorEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceErrorEvent/RTCPeerConnectionIceErrorEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a9f7059dd01ad8d9ef816b4250d8c161f50cb7fe63e9295731506f77b13185a5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 209
---

# MDN — RTCPeerConnectionIceErrorEvent: RTCPeerConnectionIceErrorEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [RTCPeerConnection: iceGatheringState property](Web-API-RTCPeerConnection-iceGatheringState--ca8c9c2749.md) · [RTCPeerConnectionIceErrorEvent](Web-API-RTCPeerConnectionIceErrorEvent--121eb25b2e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceErrorEvent/RTCPeerConnectionIceErrorEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnectioniceerrorevent/rtcpeerconnectioniceerrorevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnectioniceerrorevent/rtcpeerconnectioniceerrorevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.RTCPeerConnectionIceErrorEvent.RTCPeerConnectionIceErrorEvent`

## Reference text

The **`RTCPeerConnectionIceErrorEvent()`** constructor creates a new [RTCPeerConnectionIceErrorEvent](Web-API-RTCPeerConnectionIceErrorEvent--121eb25b2e.md) object with its `type` and other properties initialized as specified in the parameters.

Note that you will not normally create an object of this type yourself.

## Syntax

```js-nolint
new RTCPeerConnectionIceErrorEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    This is usually `"icecandidateerror"`.
- `options`
  - : An object that, _in addition to the properties defined in [Event()](https://developer.mozilla.org/en-US/docs/Web/API/Event/Event)_, can have the following properties:
    - `address` *[optional]*
      - : A string indicating the local address used to communicate with the [STUN](https://developer.mozilla.org/en-US/docs/Glossary/STUN) or [TURN](https://developer.mozilla.org/en-US/docs/Glossary/TURN) server.
        This should be set to `null` if the local IP address has not yet been exposed as part of a local [ICE](../glossary/Glossary-ICE--30f30bdbea.md) candidate.
    - `errorCode`
      - : A positive number providing the [STUN error code](https://www.iana.org/assignments/stun-parameters#stun-parameters-6) returned by the STUN or TURN server.
        If no host candidate can reach the server and the [iceGatheringState](Web-API-RTCPeerConnection-iceGatheringState--ca8c9c2749.md) is `gathering`, this should be set to `701`.
    - `errorText` *[optional]*
      - : A string providing the STUN reason text returned by the STUN or TURN server.
    - `port` *[optional]*
      - : A positive number indicating the local port used to communicate with the STUN or TURN server.
        This should be set to `null` if the connection hasn't been established (that is, if [`address`](#address) is `null`).
    - `url` *[optional]*
      - : A string indicating the URL of the STUN or TURN server being used.

### Return value

A new `RTCPeerConnectionIceErrorEvent` object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceErrorEvent/RTCPeerConnectionIceErrorEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceErrorEvent/RTCPeerConnectionIceErrorEvent)
