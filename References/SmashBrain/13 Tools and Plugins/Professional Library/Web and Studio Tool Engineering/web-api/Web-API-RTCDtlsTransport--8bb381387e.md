---
title: MDN — RTCDtlsTransport
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 75c109dface41fa07c461066098fab3a4ac21000f61ca6c16919ce89b96265e3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 653
---

# MDN — RTCDtlsTransport

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCDtlsTransport: error event](Web-API-RTCDtlsTransport-error_event--98dd052273.md) · [RTCDtlsTransport: getRemoteCertificates() method](Web-API-RTCDtlsTransport-getRemoteCertificates--c7c773d88a.md) · [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdtlstransport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdtlstransport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCDtlsTransport`

## Reference text

The **`RTCDtlsTransport`** interface provides access to information about the Datagram Transport Layer Security (**[DTLS](https://developer.mozilla.org/en-US/docs/Glossary/DTLS)**) transport over which a [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)'s [RTP](https://developer.mozilla.org/en-US/docs/Glossary/RTP) and [RTCP](https://developer.mozilla.org/en-US/docs/Glossary/RTCP) packets are sent and received by its [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) and [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) objects.

A `RTCDtlsTransport` object is also used to provide information about [SCTP](https://developer.mozilla.org/en-US/docs/Glossary/SCTP) packets transmitted and received by a connection's [data channels](Web-API-RTCDataChannel--672000652b.md).

Features of the DTLS transport include the addition of security to the underlying transport; the `RTCDtlsTransport` interface can be used to obtain information about the underlying transport and the security added to it by the DTLS layer.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport)

## Instance properties

_Also inherits properties from [EventTarget](Web-API-EventTarget--2559768534.md)._

- [iceTransport](https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport/iceTransport) *[read-only]*
  - : Returns a reference to the underlying [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) object.
- [state](https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport/state) *[read-only]*
  - : Returns a string
    which describes the underlying Datagram Transport Layer Security (**[DTLS](https://developer.mozilla.org/en-US/docs/Glossary/DTLS)**) transport state.
    It can be one of the following values:
    `new`, `connecting`, `connected`, `closed`, or `failed`.

## Instance methods

_Also inherits methods from [EventTarget](Web-API-EventTarget--2559768534.md)._

- [getRemoteCertificates()](Web-API-RTCDtlsTransport-getRemoteCertificates--c7c773d88a.md)
  - : Returns an array of [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) objects representing the remote peer's certificate chain.

## Events

- [error](Web-API-RTCDtlsTransport-error_event--98dd052273.md)
  - : Sent when a transport-level error occurs on the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).

- [statechange](https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport/statechange_event)
  - : Sent when the [state](https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport/state) of the DTLS transport changes.

## Description

### Allocation of DTLS transports

`RTCDtlsTransport` objects are created when an app calls either [setLocalDescription()](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md) or [setRemoteDescription()](Web-API-RTCPeerConnection-setRemoteDescription--218d180d81.md). The number of DTLS transports created and how they're used depends on the bundling mode used when creating the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).

[Bundling](https://datatracker.ietf.org/doc/rfc8843/) lets you use one `RTCDtlsTransport` to carry the data for multiple higher-level transports, such as multiple [RTCRtpTransceiver](Web-API-RTCRtpTransceiver--f1e27d90c7.md)s.
Whether bundling is used depends on what the other endpoint is able to negotiate. All browsers support bundling, so when both endpoints are browsers, you can rest assured that bundling will be used.

Some non-browser legacy endpoints, however, may not support bundle. To be able to negotiate with such endpoints (or to exclude them entirely), the `bundlePolicy` property may be provided when creating the connection. The `bundlePolicy` lets you control how to negotiate with these legacy endpoints. The default policy is `"balanced"`, which provides a balance between performance and compatibility.

For example, to create the connection using the highest level of bundling:

```js
const rtcConfig = {
  bundlePolicy: "max-bundle",
};

const pc = new RTCPeerConnection(rtcConfig);
```

#### When not using BUNDLE

When the connection is created without using BUNDLE, each RTP or RTCP component of each [RTCRtpTransceiver](Web-API-RTCRtpTransceiver--f1e27d90c7.md) has its own `RTCDtlsTransport`; that is, every [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) and [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md), has its own transport, and all [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) objects share a transport dedicated to SCTP.

#### When using BUNDLE

When the connection is using BUNDLE, each `RTCDtlsTransport` object represents a group of [RTCRtpTransceiver](Web-API-RTCRtpTransceiver--f1e27d90c7.md) objects. If the connection was created using `max-compat` mode, each transport is responsible for handling all communication for a given type of media (audio, video, or data channel). Thus, a connection with any number of audio and video channels will always have exactly one DTLS transport for audio and one for video communications.

Because transports are established early in the negotiation process, it's likely that it won't be known until after they're created whether or not the remote peer supports bundling. For this reason, you'll sometimes see separate transports created at first, one for each track, then see them get bundled up once it's known that bundling is possible. If your code accesses [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)s and/or [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md)s directly, you may encounter situations where they're initially separate, then half or more of them get closed and the senders and receivers updated to refer to the appropriate remaining `RTCDtlsTransport` objects.

### Data channels

[RTCDataChannel](Web-API-RTCDataChannel--672000652b.md)s use [SCTP](https://developer.mozilla.org/en-US/docs/Glossary/SCTP) to communicate. All of a peer connection's data channels share a single [RTCSctpTransport](Web-API-RTCSctpTransport--9948648ca7.md), found in the connection's [sctp](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/sctp) property.

You can, in turn, identify the `RTCDtlsTransport` used to securely encapsulate the data channels' SCTP communications by looking at the `RTCSctpTransport` object's [transport](https://developer.mozilla.org/en-US/docs/Web/API/RTCSctpTransport/transport) property.

## Examples

This example presents a function, `tallySenders()`, which iterates over an `RTCPeerConnection`'s [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)s, tallying up how many of them are in various states. The function returns an object containing properties whose values indicate how many senders are in each state.

```js
let pc = new RTCPeerConnection({ bundlePolicy: "max-bundle" });

// …

function tallySenders(pc) {
  let results = {
    transportMissing: 0,
    connectionPending: 0,
    connected: 0,
    closed: 0,
    failed: 0,
    unknown: 0,
  };

  let senderList = pc.getSenders();
  senderList.forEach((sender) => {
    let transport = sender.transport;

    if (!transport) {
      results.transportMissing++;
    } else {
      switch (transport.state) {
        case "new":
        case "connecting":
          results.connectionPending++;
          break;
        case "connected":
          results.connected++;
          break;
        case "closed":
          results.closed++;
          break;
        case "failed":
          results.failed++;
          break;
        default:
          results.unknown++;
          break;
      }
    }
  });
  return results;
}
```

Note that in this code, the `new` and `connecting` states are being treated as a single `connectionPending` status in the returned object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport)

## See also

- [RTCRtpSender.transport](Web-API-RTCRtpSender-transport--bd51be5183.md) and [RTCRtpReceiver.transport](Web-API-RTCRtpReceiver-transport--c5b68121b4.md)
- [RTCSctpTransport.transport](https://developer.mozilla.org/en-US/docs/Web/API/RTCSctpTransport/transport)
