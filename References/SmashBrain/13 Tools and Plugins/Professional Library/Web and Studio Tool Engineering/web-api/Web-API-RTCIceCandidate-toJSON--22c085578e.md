---
title: 'MDN — RTCIceCandidate: toJSON() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/toJSON
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2146330e00fa91336e484e9cefe40cae19a5dbc5c7eb8d9d955e88d495224e82
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 243
---

# MDN — RTCIceCandidate: toJSON() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceCandidate: RTCIceCandidate() constructor](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) · [RTCIceCandidate: candidate property](Web-API-RTCIceCandidate-candidate--4c2cff5816.md) · [RTCIceCandidate: usernameFragment property](Web-API-RTCIceCandidate-usernameFragment--93f822194d.md) · [Introduction to WebRTC protocols](Web-API-WebRTC_API-Protocols--39587c685a.md) · [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/toJSON) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/tojson/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/tojson/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCIceCandidate.toJSON`

## Reference text

The [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) method **`toJSON()`** converts the `RTCIceCandidate` on which it's called into JSON.

A stringified version of the object can then be obtained by calling [stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) on the returned object.

## Syntax

```js-nolint
toJSON()
```

### Parameters

None.

### Return value

<!-- RTCIceCandidateInit in spec -->

A JSON object with the following properties, which have been set to the corresponding values in the `RTCIceCandidate` object:

- `candidate` *[optional]*
  - : A string describing the network connectivity information for the candidate.
    Additional information can be found in [RTCIceCandidate.candidate](Web-API-RTCIceCandidate-candidate--4c2cff5816.md).
- `sdpMid` *[optional]*
  - : A string containing the identification tag of the media stream with which the candidate is associated, or `null` if there is no associated media stream.
    Additional information can be found in [RTCIceCandidate.sdpMid](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/sdpMid).

- `sdpMLineIndex` *[optional]*
  - : A number property containing the zero-based index of the m-line with which the candidate is associated, within the [SDP](Web-API-WebRTC_API-Protocols--39587c685a.md) of the media description, or `null` if no such associated exists.
    Additional information can be found in [RTCIceCandidate.sdpMLineIndex](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/sdpMLineIndex).

- `usernameFragment` *[optional]*
  - : A string containing the username fragment (usually referred to in shorthand as "ufrag" or "ice-ufrag").
    This fragment, along with the ICE password ("ice-pwd"), uniquely identifies a single ongoing ICE interaction (including for any communication with the [STUN](https://developer.mozilla.org/en-US/docs/Glossary/STUN) server).
    Additional information can be found in [RTCIceCandidate.usernameFragment](Web-API-RTCIceCandidate-usernameFragment--93f822194d.md).

> [!NOTE]
> The returned JSON object has the same form/properties as the `candidateInfo` object that can optionally be passed to the [RTCIceCandidate()](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) constructor to configure the candidate.

## Examples

This simple example obtains a JSON string representing an `RTCIceCandidate` found in the variable `candidate`.

```js
let jsonString = candidate.toJSON().stringify();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/toJSON)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/toJSON)
