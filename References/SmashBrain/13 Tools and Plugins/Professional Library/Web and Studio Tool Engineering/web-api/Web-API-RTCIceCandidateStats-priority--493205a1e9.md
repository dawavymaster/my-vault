---
title: 'MDN — RTCIceCandidateStats: priority property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats/priority
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 80d3660cdaed8ec581931c59f59cf278ceeac87a91d26efc82989dc7daf5fbb8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 334
---

# MDN — RTCIceCandidateStats: priority property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceCandidateStats](Web-API-RTCIceCandidateStats--babf4aeeab.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats/priority) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidatestats/priority/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidatestats/priority/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCStatsReport.type_local-candidate.priority`

## Reference text

The **`priority`** property of the [RTCIceCandidateStats](Web-API-RTCIceCandidateStats--babf4aeeab.md) dictionary is a positive integer value indicating the priority (or desirability) of the described candidate.

## Value

A positive integer indicating the priority of the [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) described by the `RTCIceCandidateStats` object.
The value may be anywhere from 1 to 2,147,483,647.

## Description

During [ICE](../glossary/Glossary-ICE--30f30bdbea.md) negotiation while setting up a WebRTC peer connection, the priority values reported to the remote peer by a [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) are used to determine which candidates are considered "more desirable".
The higher the value, the more desirable the candidate is.

### Determining priority

The ICE specification describes how user agents and other software using WebRTC should calculate the priority.
The priority of a candidate is calculated using the following variables as inputs:

- The preferability of the candidate type (local, server reflexive, peer reflexive, or relayed)
- The preferability of the candidate's specific IP address (for multihomed agents)
- The candidate's component ID (1 for RTP, 2 for RTCP)

The candidate's priority is computed using the formula (_p<sub>type</sub>_ is the priority of the candidate's type and _p<sub>local</sub>_ is the priority of the IP address):

<!-- prettier-ignore-start -->
<math display="block">
  <semantics><mrow><mi mathvariant="italic">priority</mi><mo>=</mo><msup><mn>2</mn><mn>24</mn></msup><mo>×</mo><msub><mi>p</mi><mrow><mi>type</mi></mrow></msub><mo>+</mo><msup><mn>2</mn><mn>8</mn></msup><mo>×</mo><msub><mi>p</mi><mrow><mi>local</mi></mrow></msub><mo>+</mo><mo stretchy="false">(</mo><mn>256</mn><mo>-</mo><mi mathvariant="italic">componentID</mi><mo stretchy="false">)</mo></mrow><annotation encoding="TeX">\mathit{priority} = 2^{24} \times p_{type} + 2^{8} \times p_{local} + \left(\right. 256 - \mathit{componentID} \left.\right)</annotation></semantics>
</math>
<!-- prettier-ignore-end -->

This is equivalent to mapping the priorities of the candidate type, the local IP, and the component ID into various bit ranges within the 32-bit `priority` value.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats/priority)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats/priority)

## See also

- [RFC 5245](https://www.rfc-editor.org/rfc/rfc5245.html): Recommended Formula section in the ICE specification
