---
title: 'MDN — RTCDtlsTransport: getRemoteCertificates() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport/getRemoteCertificates
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7ec7d02fa3049d3637f3a3e40e12f2258885d8a67cba710bb4bd3a7e6a556b23
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 480
---

# MDN — RTCDtlsTransport: getRemoteCertificates() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) · [SubtleCrypto: digest() method](Web-API-SubtleCrypto-digest--2ef8abf045.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md) · [Introduction to the Real-time Transport Protocol (RTP)](Web-API-WebRTC_API-Intro_to_RTP--9be582bb26.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport/getRemoteCertificates) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdtlstransport/getremotecertificates/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdtlstransport/getremotecertificates/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCDtlsTransport.getRemoteCertificates`

## Reference text

The **`getRemoteCertificates()`** method of the [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) interface returns the certificate chain of the remote peer of the DTLS connection.

## Syntax

```js-nolint
getRemoteCertificates()
```

### Parameters

None.

### Return value

An array of [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) objects that represent the remote peer's certificate chain.
Each object contains a DER-encoded X.509 certificate.

For [`new`](https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport/state#new) connections, this is an empty array.
It is populated with the certificates from the remote peer when the state of the transport changes to [`connected`](https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport/state#connected).

### Exceptions

None

## Description

WebRTC media and data channels are secured using Datagram Transport Layer Security (DTLS).
During signaling, each endpoint advertises the fingerprint of the DTLS certificate it will present.
During the DTLS handshake, the browser verifies that the certificate presented by the remote peer matches the fingerprint in the negotiated SDP.

DTLS guarantees the connected peer is the one you've been negotiating with, because only that peer has the private key matching the certificate whose fingerprint was exchanged during signaling.
However, since WebRTC uses self-signed certificates rather than those issued by a certificate authority, the certificate does not identify the person, service, or device at the other end.
Establishing the identity of the remote peer usually requires an out-of-band mechanism such as comparing certificate fingerprints verbally over a phone call, or using a separate authenticated channel.

The `getRemoteCertificates()` method allows you to get the remote certificates used by DTLS and use them for _application-layer_ authentication of the remote peer.

For fingerprint continuity, each peer must use the same certificate across sessions, rather than generating a new one each time they connect.
After connecting to the remote peer, you'd exchange information out-of-band to verify that it is the intended party, and use `getRemoteCertificates()` to get its certificates.
When you subsequently connect to that remote peer, you'd only allow communication if it has exactly the same certificate fingerprints.
There is still a window for a person-in-the-middle attack, but it only exists for the very first connection between peers.

Note that `getRemoteCertificates()` returns raw DER-encoded X.509 certificates as `ArrayBuffer` objects.
Distinguished Encoding Rules (DER) is the binary serialization format used for X.509 certificates in TLS and DTLS.
Unlike [RTCCertificate](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificate), these buffers do not expose fingerprints and expiration dates directly.
To work with them you must process the raw bytes: you can hash the buffer with [SubtleCrypto.digest()](Web-API-SubtleCrypto-digest--2ef8abf045.md) to compute a fingerprint (as shown in the example below) or pass it to an X.509 parsing library to inspect individual fields.

## Example

### Basic usage

This example shows how to fingerprint the remote peer's certificate after the DTLS handshake and compare it against a stored value.

```js
async function getRemoteFingerprint(dtlsTransport) {
  const certs = dtlsTransport.getRemoteCertificates();
  if (certs.length === 0) {
    return null;
  }

  // Hash the raw DER-encoded certificate with SHA-256
  const digest = await crypto.subtle.digest("SHA-256", certs[0]);

  // Format as colon-separated hex, matching the SDP a=fingerprint convention
  return Array.from(new Uint8Array(digest))
    .map((b) => b.toString(16).padStart(2, "0"))
    .join(":");
}

// Call after the DTLS handshake is complete
pc.addEventListener("connectionstatechange", async () => {
  if (pc.connectionState === "connected") {
    const sender = pc.getSenders()[0];
    if (!sender?.transport) return;

    const fingerprint = await getRemoteFingerprint(sender.transport);
    if (!fingerprint) return;
    const stored = localStorage.getItem("remote-peer-fingerprint");

    if (!stored) {
      localStorage.setItem("remote-peer-fingerprint", fingerprint);
    } else if (stored !== fingerprint) {
      console.error("Certificate mismatch — closing connection");
      pc.close();
    }
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport/getRemoteCertificates)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDtlsTransport/getRemoteCertificates)

## See also

- [RTCPeerConnection.generateCertificate()](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/generateCertificate)
- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Introduction to the Real-time Transport Protocol (RTP)](Web-API-WebRTC_API-Intro_to_RTP--9be582bb26.md)
