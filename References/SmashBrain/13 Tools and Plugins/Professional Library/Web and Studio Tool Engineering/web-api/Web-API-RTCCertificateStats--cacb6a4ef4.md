---
title: MDN — RTCCertificateStats
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificateStats
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 05c721d7100e1eee5173bb1dfaa8c88a2fae66dd0167b91480bb6326977a9362
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 286
---

# MDN — RTCCertificateStats

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) · [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: getStats() method](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md) · [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificateStats) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtccertificatestats/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtccertificatestats/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCStatsReport.type_certificate`

## Reference text

The **`RTCCertificateStats`** dictionary of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md) is used to report information about a certificate used by an [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) and its underlying [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md).

The report can be obtained by iterating the [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) returned by [RTCPeerConnection.getStats()](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md) until you find an entry with the [`type`](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificateStats/type) of `certificate`.

## Instance properties

- [base64Certificate](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificateStats/base64Certificate)
  - : A string containing the base-64 representation of the DER-encoded certificate.
- [fingerprint](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificateStats/fingerprint)
  - : A string containing the certificate fingerprint, which is calculated using the hash function specified in [`fingerprintAlgorithm`](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificateStats/fingerprintAlgorithm).
- [fingerprintAlgorithm](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificateStats/fingerprintAlgorithm)
  - : A string containing the hash function used to compute the certificate [`fingerprint`](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificateStats/fingerprint), such as "sha-256".
- [issuerCertificateId](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificateStats/issuerCertificateId) *[experimental]*
  - : A string containing the `id` of the `RTCCertificateStats` object in this report that contains the next certificate in the certificate chain.
    This will not be set if the current certificate is a self-signed certificate or the end of the certificate chain (a root certificate).

### Common instance properties

The following properties are common to all WebRTC statistics objects (See [`RTCStatsReport`](Web-API-RTCStatsReport--2f11e0381d.md) for more information).

<!-- RTCStats -->

- [id](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificateStats/id)
  - : A string that uniquely identifies the object that is being monitored to produce this set of statistics.
- [timestamp](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificateStats/timestamp)
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) object indicating the time at which the sample was taken for this statistics object.
- [type](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificateStats/type)
  - : A string with the value `"certificate"`, indicating the type of statistics that the object contains.

## Examples

### Basic usage

Given a variable `myPeerConnection`, which is an instance of [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md), the code below uses `await` to wait for the statistics report, and then iterates it using `RTCStatsReport.forEach()`.
It then filters the dictionaries for just those reports that have the type of `certificate` and logs the result.

```js
const stats = await myPeerConnection.getStats();

stats.forEach((report) => {
  if (report.type === "certificate") {
    // Log the certificate information
    console.log(report);
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificateStats)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificateStats)

## See also

- [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md)
- [RTCCertificate](https://developer.mozilla.org/en-US/docs/Web/API/RTCCertificate)
