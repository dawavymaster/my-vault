---
title: 'MDN — RTCPeerConnection: getConfiguration() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/getConfiguration
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 36ab203d4d2a69b8c993baa38f7db78ed8441273f985adfa2fe41252a8719dea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 207
---

# MDN — RTCPeerConnection: getConfiguration() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: RTCPeerConnection() constructor](Web-API-RTCPeerConnection-RTCPeerConnection--60200b9f8d.md) · [RTCPeerConnection: generateCertificate() static method](Web-API-RTCPeerConnection-generateCertificate_static--002bd77b39.md) · [RTCPeerConnection: setConfiguration() method](Web-API-RTCPeerConnection-setConfiguration--5530235d34.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/getConfiguration) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/getconfiguration/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/getconfiguration/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCPeerConnection.getConfiguration`

## Reference text

The **`getConfiguration()`** method of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface returns an object which indicates the current configuration of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) on which the method is called.

The returned configuration is the last configuration applied via [setConfiguration()](Web-API-RTCPeerConnection-setConfiguration--5530235d34.md), or if
`setConfiguration()` hasn't been called, the configuration the `RTCPeerConnection` was constructed with.
The configuration includes a list of the ICE servers used by the connection, information about transport policies, and identity information.

## Syntax

```js-nolint
getConfiguration()
```

### Parameters

None.

### Return value

An object describing the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)'s current configuration.
See [`RTCPeerConnection()`](Web-API-RTCPeerConnection-RTCPeerConnection--60200b9f8d.md) for more information on what options are allowed.

## Examples

This example adds a new certificate to an active connection if it doesn't already have
one in use.

```js
let configuration = myPeerConnection.getConfiguration();

if (configuration.certificates?.length === 0) {
  RTCPeerConnection.generateCertificate({
    name: "RSASSA-PKCS1-v1_5",
    hash: "SHA-256",
    modulusLength: 2048,
    publicExponent: new Uint8Array([1, 0, 1]),
  }).then((cert) => {
    configuration.certificates = [cert];
    myPeerConnection.setConfiguration(configuration);
  });
}
```

This example fetches the current configuration of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md), then looks to see if it has any certificates set by examining whether or not (a) the configuration has a value for `certificates`, and (b) whether its length is zero.

If it's determined that there are no certificates in place, [RTCPeerConnection.generateCertificate()](Web-API-RTCPeerConnection-generateCertificate_static--002bd77b39.md) is called to create a new certificate; we provide a fulfillment handler which adds a new array containing the one newly-created certificate to the current configuration and passes it to [setConfiguration()](Web-API-RTCPeerConnection-setConfiguration--5530235d34.md) to add the certificate to the connection.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/getConfiguration)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/getConfiguration)

## See also

- [RTCPeerConnection.setConfiguration()](Web-API-RTCPeerConnection-setConfiguration--5530235d34.md)
- [RTCPeerConnection()](Web-API-RTCPeerConnection-RTCPeerConnection--60200b9f8d.md)
- [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)
