---
title: 'MDN — RTCIceCandidate: priority property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/priority
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 815cf193cc2e666578c8ae070947f172f57201ec326300c69d375af76b2d790f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 229
---

# MDN — RTCIceCandidate: priority property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceCandidate: RTCIceCandidate() constructor](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) · [RTCPeerConnection: addIceCandidate() method](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/priority) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/priority/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/priority/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCIceCandidate.priority`

## Reference text

The **[RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md)** interface's read-only **`priority`** property specifies the candidate's priority according to the remote peer; the higher this value is, the better the remote peer considers the candidate to be.

The `priority` field's value is set from the `candidateInfo` options object passed to the [RTCIceCandidate()](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) constructor.
You can't specify the value of `priority` directly in the options object, but its value is automatically extracted from the object's `candidate` a-line, if it's formatted properly.

## Value

A long, unsigned integer value indicating the priority of the candidate according to the remote peer.
The larger this value is, the more preferable the remote peer considers this candidate to be.

`priority` is initialized to `null` if it is not specified in the `candidate`, or if the `candidate` string can't be parsed properly.

> [!NOTE]
> If `priority` is `null`, passing the
> candidate to [addIceCandidate()](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md)
> will fail, throwing an `OperationError` exception. This applies only if the
> candidate implements the `priority` property.

## Usage notes

Consider this [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) attribute line (a-line) which describes an ICE candidate:

```plain
a=candidate:4234997325 1 udp 2043278322 192.0.2.172 44323 typ host
```

The priority is the number after the protocol, so it's the fourth field in the candidate string.
In this example, the priority is 2043278322.

## Examples

This candidate examines the `priority` of the candidate and, if it's greater
than the priority of a previously-seen candidate, remembers the candidate for later use.

```js
let bestCandidate = {
  candidate: "",
  sdpMid: null,
  sdpMLineIndex: null,
  priority: 0,
};

function handleCandidate(candidateString) {
  const candidate = new RTCIceCandidate(candidateString);

  if (candidate.priority > bestCandidate.priority) {
    bestCandidate = candidate;
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/priority)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/priority)
