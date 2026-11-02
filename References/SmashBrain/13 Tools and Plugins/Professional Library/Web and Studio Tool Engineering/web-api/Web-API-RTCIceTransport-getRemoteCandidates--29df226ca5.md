---
title: 'MDN — RTCIceTransport: getRemoteCandidates() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/getRemoteCandidates
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7f932278631ee3e9186f39685e75fdfc32aa58e414e3b14773dddce64eacd0b5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 150
---

# MDN — RTCIceTransport: getRemoteCandidates() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) · [RTCIceTransport: getSelectedCandidatePair() method](Web-API-RTCIceTransport-getSelectedCandidatePair--dbfb5c9841.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: addIceCandidate() method](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/getRemoteCandidates) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicetransport/getremotecandidates/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicetransport/getremotecandidates/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCIceTransport.getRemoteCandidates`

## Reference text

The **`getRemoteCandidates()`** method of the [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) interface returns an array that contains one [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) for each of the candidates that have been received from the remote peer so far during the current [ICE](../glossary/Glossary-ICE--30f30bdbea.md) gathering session.

Each time your signaling code calls [RTCPeerConnection.addIceCandidate()](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md) to add a received candidate to the ICE session, the ICE agent places it in the list returned by this function.

## Syntax

```js-nolint
getRemoteCandidates()
```

### Parameters

None.

### Return value

An array containing one [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) object for each candidate that has been received so far from the remote peer during the current ICE candidate gathering session.

It's important to keep in mind that there's no way to correlate these remote candidates with compatible local candidates.
To find the best match found so far, call [RTCIceTransport.getSelectedCandidatePair()](Web-API-RTCIceTransport-getSelectedCandidatePair--dbfb5c9841.md).

## Example

This simple example gets the remote candidate list from the [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) for the first [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) on the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md), then outputs to the console all of the candidates in the list.

```js
const remoteCandidates = pc
  .getSenders()[0]
  .transport.transport.getRemoteCandidates();

remoteCandidates.forEach((candidate, index) => {
  console.log(`Candidate ${index}: ${candidate.candidate}`);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/getRemoteCandidates)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/getRemoteCandidates)
