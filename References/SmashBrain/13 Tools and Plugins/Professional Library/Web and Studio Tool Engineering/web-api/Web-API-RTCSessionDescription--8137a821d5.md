---
title: MDN — RTCSessionDescription
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCSessionDescription
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 39636ffc58024e342cc43298e5e500892d1e2b1666109cbe207c1ac561eb7b30
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 189
---

# MDN — RTCSessionDescription

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCPeerConnection: setLocalDescription() method](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md) · [RTCPeerConnection: setRemoteDescription() method](Web-API-RTCPeerConnection-setRemoteDescription--218d180d81.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md) · [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCSessionDescription) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcsessiondescription/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcsessiondescription/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCSessionDescription`

## Reference text

The **`RTCSessionDescription`** interface describes one end of a connection—or potential connection—and how it's configured. Each `RTCSessionDescription` consists of a description [type](https://developer.mozilla.org/en-US/docs/Web/API/RTCSessionDescription/type) indicating which part of the offer/answer negotiation process it describes and of the [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) descriptor of the session.

The process of negotiating a connection between two peers involves exchanging `RTCSessionDescription` objects back and forth, with each description suggesting one combination of connection configuration options that the sender of the description supports. Once the two peers agree upon a configuration for the connection, negotiation is complete.

## Constructor

- [RTCSessionDescription()](https://developer.mozilla.org/en-US/docs/Web/API/RTCSessionDescription/RTCSessionDescription) *[deprecated]*
  - : Creates a new `RTCSessionDescription` by specifying the `type` and `sdp`. All methods that accept `RTCSessionDescription` objects also accept objects with the same properties, so you can use a plain object instead of creating an `RTCSessionDescription` instance.

## Instance properties

_The `RTCSessionDescription` interface doesn't inherit any properties._

- [RTCSessionDescription.type](https://developer.mozilla.org/en-US/docs/Web/API/RTCSessionDescription/type) *[read-only]*
  - : An enum describing the session description's type.
- [RTCSessionDescription.sdp](https://developer.mozilla.org/en-US/docs/Web/API/RTCSessionDescription/sdp) *[read-only]*
  - : A string containing the [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) describing the session.

## Instance methods

_The `RTCSessionDescription` interface doesn't inherit any methods._

- [RTCSessionDescription.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/RTCSessionDescription/toJSON)
  - : Returns a JSON-serializable plain object representing the `RTCSessionDescription` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Example

```js
signalingChannel.onmessage = (evt) => {
  if (!pc) start(false);

  const message = JSON.parse(evt.data);
  if (message.type && message.sdp) {
    pc.setRemoteDescription(
      new RTCSessionDescription(message),
      () => {
        // if we received an offer, we need to answer
        if (pc.remoteDescription.type === "offer") {
          pc.createAnswer(localDescCreated, logError);
        }
      },
      logError,
    );
  } else {
    pc.addIceCandidate(
      new RTCIceCandidate(message.candidate),
      () => {},
      logError,
    );
  }
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCSessionDescription)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCSessionDescription)

## See also

- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
- [RTCPeerConnection.setLocalDescription()](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md) and [RTCPeerConnection.setRemoteDescription()](Web-API-RTCPeerConnection-setRemoteDescription--218d180d81.md)
