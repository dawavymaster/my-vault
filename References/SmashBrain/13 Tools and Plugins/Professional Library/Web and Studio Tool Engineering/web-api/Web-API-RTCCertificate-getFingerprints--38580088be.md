---
title: 'MDN — RTCCertificate: getFingerprints() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificate/getFingerprints
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 151ad845b8fe1c75baad390306b486173c16a7050322841e3796ccb6577a045f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 516
---

# MDN — RTCCertificate: getFingerprints() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IndexedDB API](Web-API-IndexedDB_API--e275a22abb.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: generateCertificate() static method](Web-API-RTCPeerConnection-generateCertificate_static--002bd77b39.md) · [RTCPeerConnection: getConfiguration() method](Web-API-RTCPeerConnection-getConfiguration--04193ced66.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificate/getFingerprints) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtccertificate/getfingerprints/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtccertificate/getfingerprints/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCCertificate.getFingerprints`

## Reference text

The **`getFingerprints()`** method of the **[RTCCertificate](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificate)** interface is used to get an array of certificate fingerprints.

This can be used in application-level code to get certificate fingerprints, which are [hashes](https://developer.mozilla.org/en-US/docs/Glossary/hash%20function) of the certificate created using the various algorithms supported by the browser.

## Syntax

```js-nolint
getFingerprints()
```

### Parameters

None.

### Return value

An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of fingerprint values.
Each fingerprint is represented by an object with the following properties:

- `algorithm`
  - : A string indicating the hash function algorithm used to create the fingerprint in `value`.
    Allowed values include: `"sha-1"`, `"sha-224"`, `"sha-256"`, `"sha-384"`, `"sha-512"`, `"md5"`, `"md2"`.<!-- from [RFC4572] Section 5. -->
- `value`
  - : A string containing the certificate fingerprint in lowercase hex string, as calculated with the `algorithm` hash function.
    The format is more precisely defined in [RFC4572, Section 5](https://www.rfc-editor.org/info/rfc4572/#section-5).

## Description

The [RTCCertificate](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificate) instances used for a particular [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) can be created using the [RTCPeerConnection.generateCertificate()](Web-API-RTCPeerConnection-generateCertificate_static--002bd77b39.md) static method or fetched from storage in an [IndexedDB](Web-API-IndexedDB_API--e275a22abb.md), and set in the constructor.
If no certificates are passed in the constructor they will be created automatically, in which case the certificates used can be fetched with [RTCPeerConnection.getConfiguration()](Web-API-RTCPeerConnection-getConfiguration--04193ced66.md).

Browsers will automatically exchange certificates and fingerprints associated with each [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) during the SDP offer phase, and these will be used as part of the DTLS handshake to verify that the remote party matches the certificate/endpoint send in the SDP.
This provides a low-level validation that the WebRTC communication is being set up with the remote party that initiated the offer, but does not, for example, provide any validation of the identity of the communicating users.

In some cases it can be useful for the application layer to share certificate fingerprints out-of-band:

- If a trust relationship has been established between two web-browsers it can be persisted by storing the certificates and reusing them in a later session (up to a year later).
  The trusted certificates are identified by their fingerprints.
- Peers that want to identify a particular user can send fingerprints and validate the associated user "out of band" (i.e., outside of the browser-mediated WebRTC communications flow).
  The application can use the fingerprint to identify later sessions with the specific user.
- In some conferencing server ("middlebox") implementations, the server may need to know the fingerprints before doing any offer/answer.

Peers may support different sets of algorithms.
When comparing certificates, all fingerprint values for the set of algorithms supported by peers should match.

## Examples

### Getting certificate fingerprints

This example shows how you might get certificate fingerprints from the local peer and compare them to fingerprints from the remote peer.

First we create a connection and get certificates and their fingerprints.
We get the fingerprints from the remote peer using "some out of band mechanism".

```js
// Get the certificate fingerprints from the local peer.
const rtcPeerConnection = new RTCPeerConnection();
const configuration = rtcPeerConnection.getConfiguration();
const certificates = configuration.certificates;
let fingerprintsFromClient;

if (certificates && certificates.length > 0) {
  for (const cert of certificates) {
    // For purpose of demonstration, just get first certificate
    fingerprintsFromClient = cert.getFingerprints();
    break;
  }
}

// Get the certificate fingerprints from the remote peer for particular certificate (pseudo code)
const fingerprintsFromServer = [/* … */];
```

There are numerous ways to compare the fingerprint arrays for a particular certificate.
Here we convert the arrays to dictionary objects where the algorithm name is the property and then compare them.
This works because only one fingerprint value can exist for each algorithm.
(There are many other ways to sort and compare the two arrays).

```js
let clientFingerprintDict = Object.fromEntries(
  fingerprintsFromClient.map((x) => [x.algorithm, x.value]),
);
let serverFingerprintDict = Object.fromEntries(
  fingerprintsFromServer.map((x) => [x.algorithm, x.value]),
);

// Function to compare two objects and return true if there are common properties
// and all common properties match.
function compareObjects(obj1, obj2) {
  const commonProperties = Object.keys(obj1).filter((prop) =>
    Object.hasOwn(obj2, prop),
  );
  // Return false if there are no common properties
  if (Object.keys(commonProperties).length === 0) return false;

  // Return false if any common properties don't match
  for (const prop of commonProperties) {
    if (obj1[prop] !== obj2[prop]) {
      return false;
    }
  }

  return true;
}

const matchingFingerprints = compareObjects(
  clientFingerprintDict,
  serverFingerprintDict,
);
console.log(matchingFingerprints);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificate/getFingerprints)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificate/getFingerprints)
