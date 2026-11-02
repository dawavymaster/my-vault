---
title: 'MDN — RTCDtlsTransport: error event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport/error_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cf084d0c324156ddc624efbe8c07c8f51c5f54be1970aaf73f8f39d5657e8b2e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 228
---

# MDN — RTCDtlsTransport: error event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) · [RTCError](Web-API-RTCError--bc0954bbcc.md) · [RTCError: errorDetail property](Web-API-RTCError-errorDetail--7d8986af45.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport/error_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdtlstransport/error_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdtlstransport/error_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.RTCDtlsTransport.error_event`

## Reference text

An [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) receives an `error` event when a transport-level error occurs on the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("error", (event) => { })

onerror = (event) => { }
```

## Event type

An [RTCErrorEvent](https://developer.mozilla.org/en-US/docs/Web/API/RTCErrorEvent). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport/error_event)

## Description

Transport-level errors will have one of the following values for the specified error's [RTCError](Web-API-RTCError--bc0954bbcc.md) property [errorDetail](Web-API-RTCError-errorDetail--7d8986af45.md):

- `dtls-failure`
  - : The negotiation of the [DTLS](https://developer.mozilla.org/en-US/docs/Glossary/DTLS) connection failed, or the connection was terminated with a fatal error. The error's [message](https://developer.mozilla.org/en-US/docs/Web/API/DOMException/message) contains details about the nature of the error. If a fatal error is _received_, the error object's [receivedAlert](https://developer.mozilla.org/en-US/docs/Web/API/RTCError/receivedAlert) property is set to the value of the DTLS alert received. If, on the other hand, a fatal error was _sent_, the [sentAlert](https://developer.mozilla.org/en-US/docs/Web/API/RTCError/sentAlert) is set to the alert's value.
- `fingerprint-failure`
  - : The remote certificate for the [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) didn't match any of the fingerprints listed in the SDP. If the remote peer can't match the local certificate against the provided fingerprints, this error doesn't occur, though this situation may result instead in a `dtls-failure` error.

## Examples

### Basic usage

Given an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md), `pc`, the following code handles a DTLS transport error:

```js
const dtlsTransport = pc.getSenders()[0].transport;

dtlsTransport.addEventListener("error", (ev) => {
  const err = ev.error;
  // …
});
```

The same code, using the `onerror` event handler property, looks like this:

```js
dtlsTransport.onerror = (ev) => {
  const err = ev.error;
  // …
};
```

> [!NOTE]
> Since `RTCError` is not one of the legacy errors, the value of [code](https://developer.mozilla.org/en-US/docs/Web/API/DOMException/code) is always 0.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport/error_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport/error_event)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
