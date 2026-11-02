---
title: 'MDN — RTCPeerConnection: generateCertificate() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/generateCertificate_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0031088fdaa750d494ab732f41aa1d73207f9e1b1d3b2ab7b8618452bc253e41
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 367
---

# MDN — RTCPeerConnection: generateCertificate() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Website security](../learn_web_development/Learn_web_development-Extensions-Server-side-First_steps-Website_--96d6415b16.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [SubtleCrypto: generateKey() method](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md) · [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/generateCertificate_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/generatecertificate_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/generatecertificate_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.RTCPeerConnection.generateCertificate_static`

## Reference text

The **`generateCertificate()`** static function of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface creates an X.509 certificate and corresponding private key, returning a promise that resolves with the new [RTCCertificate](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificate) once it's generated.

## Syntax

```js-nolint
RTCPeerConnection.generateCertificate(keygenAlgorithm)
```

### Parameters

- `keygenAlgorithm`
  - : A [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md) algorithm identifier string or object. See [SubtleCrypto.generateKey()](Web-API-SubtleCrypto-generateKey--7bfa70b6e3.md) for details on the format of the object.

> [!NOTE]
> `generateCertificate()` is a static method, so it is always called on the `RTCPeerConnection` interface itself, not an instance thereof.

### Return value

A promise which resolves to a new [RTCCertificate](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificate) object containing a new key based on the specified options.

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the normalized form of `keygenAlgorithm` specifies an algorithm or algorithm settings that the browser doesn't support, or which it does not allow for use with an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).

Other errors may occur; for example, if the specified `keygenAlgorithm` can't be successfully converted into an [RTCCertificateExpiration](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificateExpiration) dictionary, the error that occurs during that conversion will be thrown.

## Description

If a string is specified, it must be a [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md)-compatible algorithm name string.
Alternatively, you can provide specific details for the algorithm's configuration by providing an object based on one of the Web Crypto API's [Algorithm](https://developer.mozilla.org/en-US/docs/Web/API/CryptoKey/algorithm) class's subclasses.

### Standard configurations

All browsers are required to support the following two configurations.
It's entirely possible that a browser's _default_ settings may be different, but these are always supported.

#### RSASSA-PKCS1-v1_5

```js
let stdRSACertificate = {
  name: "RSASSA-PKCS1-v1_5",
  modulusLength: 2048,
  publicExponent: new Uint8Array([1, 0, 1]),
  hash: "SHA-256",
};
```

#### ECDSA

```js
let stdECDSACertificate = {
  name: "ECDSA",
  namedCurve: "P-256",
};
```

### Certificate expiration time

By default the new certificate is configured with `expires` set to a value of 2592000000 milliseconds, or 30 days.
The expiration time cannot exceed 31536000000 milliseconds, or 365 days.
It's also useful to note that browsers may further restrict the expiration time of certificates if they choose.

## Examples

### Specifying algorithm details

This example requests a new RSASSA-PKCS1-v1_5 certificate using a SHA-256 hash and a modulus length of 2048.

```js
RTCPeerConnection.generateCertificate({
  name: "RSASSA-PKCS1-v1_5",
  hash: "SHA-256",
  modulusLength: 2048,
  publicExponent: new Uint8Array([1, 0, 1]),
}).then((cert) => {
  const pc = new RTCPeerConnection({ certificates: [cert] });
});
```

### Specifying an algorithm by name

The example below specifies a string requesting an [ECDSA](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) certificate.

```js
RTCPeerConnection.generateCertificate("ECDSA");
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/generateCertificate_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/generateCertificate_static)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Web Crypto API](Web-API-Web_Crypto_API--8a811257c9.md)
- [Website security](../learn_web_development/Learn_web_development-Extensions-Server-side-First_steps-Website_--96d6415b16.md)
- [Web security](../web-security/Web-Security--9f10cefc0d.md)
- [Symmetric-key cryptography](https://developer.mozilla.org/en-US/docs/Glossary/Symmetric-key%20cryptography)
- [Crypto](https://developer.mozilla.org/en-US/docs/Web/API/Crypto)
