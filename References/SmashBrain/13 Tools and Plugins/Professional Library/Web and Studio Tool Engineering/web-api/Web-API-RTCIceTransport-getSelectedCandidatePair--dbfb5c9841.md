---
title: 'MDN — RTCIceTransport: getSelectedCandidatePair() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/getSelectedCandidatePair
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1fde7cb6d148f451a0c5e534fec8f99448cefffc5896a8f73d8e7bab369d6a6a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
---

# MDN — RTCIceTransport: getSelectedCandidatePair() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) · [RTCIceTransport: selectedcandidatepairchange event](Web-API-RTCIceTransport-selectedcandidatepairchange_event--b440989b9e.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/getSelectedCandidatePair) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicetransport/getselectedcandidatepair/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicetransport/getselectedcandidatepair/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCIceTransport.getSelectedCandidatePair`

## Reference text

The **`getSelectedCandidatePair()`** method of the [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) interface returns an [RTCIceCandidatePair](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePair) instance containing the current best-choice pair of [ICE](../glossary/Glossary-ICE--30f30bdbea.md) candidates describing the configuration of the endpoints of the transport.

## Syntax

```js-nolint
getSelectedCandidatePair()
```

### Parameters

None.

### Return value

An [RTCIceCandidatePair](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePair) instance describing the configurations of the currently-selected candidate pair's [local](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePair/local) and [remote](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePair/remote) endpoints.

The return value is `null` if no pair of candidates has been selected yet.

## Description

As the ICE agent performs negotiation of a [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md), it gathers and analyzes candidate configurations from each of the two peers.
As soon as it finds an acceptable matching pair of candidates, meeting the requirements for the connection, a [selectedcandidatepairchange](Web-API-RTCIceTransport-selectedcandidatepairchange_event--b440989b9e.md) event is fired at the [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md).
From that time forward, the best matching pair of candidates will always be available by calling `getSelectedCandidatePair()`.

As ICE negotiation continues, any time a pair of candidates is discovered that is better than the currently-selected pair, the new pair is selected, replacing the previous pairing, and the `selectedcandidatepairchange` event is fired again.

> [!NOTE]
> It's possible for one of the configurations in the selected candidate pair to remain unchanged when a new pairing is chosen.

## Examples

See [`RTCIceTransport.onselectedcandidatepairchange`](Web-API-RTCIceTransport-selectedcandidatepairchange_event--b440989b9e.md) for example code.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/getSelectedCandidatePair)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/getSelectedCandidatePair)
