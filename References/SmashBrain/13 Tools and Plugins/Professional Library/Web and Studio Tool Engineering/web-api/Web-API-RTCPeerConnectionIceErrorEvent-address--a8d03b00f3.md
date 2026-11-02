---
title: 'MDN — RTCPeerConnectionIceErrorEvent: address property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceErrorEvent/address
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2955fe81fd1f9ae6a0a81982fdfb958107977783d8ba371d8a4073f42a7a59d2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — RTCPeerConnectionIceErrorEvent: address property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCPeerConnection: icecandidateerror event](Web-API-RTCPeerConnection-icecandidateerror_event--f328c06821.md) · [RTCPeerConnectionIceErrorEvent](Web-API-RTCPeerConnectionIceErrorEvent--121eb25b2e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceErrorEvent/address) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnectioniceerrorevent/address/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnectioniceerrorevent/address/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCPeerConnectionIceErrorEvent.address`

## Reference text

The **`address`** property of the [RTCPeerConnectionIceErrorEvent](Web-API-RTCPeerConnectionIceErrorEvent--121eb25b2e.md) interface is a string that indicates the local IP address used to communicate with the [STUN](https://developer.mozilla.org/en-US/docs/Glossary/STUN) or [TURN](https://developer.mozilla.org/en-US/docs/Glossary/TURN) server when the error occurred.

## Value

A string specifying the local IP address of the network connection to the ICE server with which negotiations were occurring when the error occurred.
This address identifies the network interface on the local device used to attempt to establish the connection to the remote peer.

This can be useful on multi-homed systems—devices with more than one network connection—to determine which network interface is being used.
For example, on a mobile phone, there are typically at least two network interfaces available: a cellular connection and a Wi-Fi connection.

If the local IP address isn't exposed as part of a local ICE candidate, the value of `address` is `null`.

## Examples

### Basic usage

This example creates a handler for [icecandidateerror](Web-API-RTCPeerConnection-icecandidateerror_event--f328c06821.md) events, which creates human-readable messages describing the local network interface for the connection and the ICE server used to attempt the connection.
It then calls a function to display those messages and the value of the event's [errorText](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceErrorEvent/errorText) property.

```js
pc.addEventListener("icecandidateerror", (event) => {
  const networkInfo = `[Local interface: ${event.address}:${event.port}]`;
  const iceServerInfo = `[ICE server: ${event.url}]`;

  showMessage(event.errorText, iceServerInfo, networkInfo);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceErrorEvent/address)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceErrorEvent/address)
