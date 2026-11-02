---
title: 'MDN — RTCIceCandidate: RTCIceCandidate() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/RTCIceCandidate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e9992cdfb302f4061e101677f18ee033d36daf5a3e12ec77c7bbf9b1cb457311
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 627
---

# MDN — RTCIceCandidate: RTCIceCandidate() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceCandidate: address property](Web-API-RTCIceCandidate-address--4782440c74.md) · [RTCIceCandidate: candidate property](Web-API-RTCIceCandidate-candidate--4c2cff5816.md) · [RTCIceCandidate: component property](Web-API-RTCIceCandidate-component--5c87b1fa97.md) · [RTCIceCandidate: foundation property](Web-API-RTCIceCandidate-foundation--66b4ed52ee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/RTCIceCandidate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/rtcicecandidate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/rtcicecandidate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.RTCIceCandidate.RTCIceCandidate`

## Reference text

The
**`RTCIceCandidate()`**
constructor creates and returns a new [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) object, which can
be configured to represent a single [ICE](../glossary/Glossary-ICE--30f30bdbea.md) candidate.

## Syntax

```js-nolint
new RTCIceCandidate()
new RTCIceCandidate(candidateInfo)
```

### Parameters

- `candidateInfo` *[optional]*
  - : An optional object that can be provided to configure the candidate.
    The object has the following properties:

    <!-- The spec calls this object an RTCIceCandidateInit -->
    - `candidate` *[optional]*
      - : A string describing the properties of the candidate, taken directly from the [SDP](Web-API-WebRTC_API-Protocols--39587c685a.md) attribute `"candidate"`.
        The candidate string specifies the network connectivity information for the candidate.
        If the `candidate` is an empty string (`""`), the end of the candidate list has been reached; this candidate is known as the "end-of-candidates" marker.

        The syntax of the candidate string is described in [RFC 5245](https://www.rfc-editor.org/rfc/rfc5245.html).
        For an a-line (attribute line) that looks like this:

        ```plain
        a=candidate:4234997325 1 udp 2043278322 192.0.2.172 44323 typ host
        ```

        the corresponding `candidate` string's value will be
        `"candidate:4234997325 1 udp 2043278322 192.0.2.172 44323 typ host"`.

        The [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) always prefers candidates with the highest [priority](Web-API-RTCIceCandidate-priority--6aa22a8297.md), all else being equal.
        In the example above, the priority is `2043278322`. The attributes are all separated by a single space character, and are in a specific order.
        The complete list of attributes for this example candidate is:
        - [foundation](Web-API-RTCIceCandidate-foundation--66b4ed52ee.md) = 4234997325
        - [component](Web-API-RTCIceCandidate-component--5c87b1fa97.md) = `"rtp"` (the number 1 is encoded to this string; 2 becomes `"rtcp"`)
        - [protocol](Web-API-RTCIceCandidate-protocol--1f157ba44f.md) = `"udp"`
        - [priority](Web-API-RTCIceCandidate-priority--6aa22a8297.md) = 2043278322
        - [ip](Web-API-RTCIceCandidate-address--4782440c74.md) = `"192.0.2.172"`
        - [port](Web-API-RTCIceCandidate-port--ca6f1aa245.md) = 44323
        - [type](Web-API-RTCIceCandidate-type--3578e4955b.md) = `"host"`

        Additional information can be found in [RTCIceCandidate.candidate](Web-API-RTCIceCandidate-candidate--4c2cff5816.md).

        > [!NOTE]
        > For backward compatibility with older versions of the WebRTC specification, the constructor also accepts this string directly as an argument.

    - `sdpMid` *[optional]*
      - : A string containing the identification tag of the media stream with which the candidate is associated, or `null` if there is no associated media stream. The default is `null`.

        Additional information can be found in [RTCIceCandidate.sdpMid](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/sdpMid).

    - `sdpMLineIndex` *[optional]*
      - : A number property containing the zero-based index of the m-line with which the candidate is associated, within the [SDP](Web-API-WebRTC_API-Protocols--39587c685a.md) of the media description, or `null` if no such associated exists. The default is `null`.

        Additional information can be found in [RTCIceCandidate.sdpMLineIndex](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/sdpMLineIndex).

    - `usernameFragment` *[optional]*
      - : A string containing the username fragment (usually referred to in shorthand as "ufrag" or "ice-ufrag").
        This fragment, along with the ICE password ("ice-pwd"), uniquely identifies a single ongoing ICE interaction (including for any communication with the [STUN](https://developer.mozilla.org/en-US/docs/Glossary/STUN) server).

        The string is generated by WebRTC at the beginning of the session.
        It may be up to 256 characters long, and at least 24 bits must contain random data.
        It has no default value and is not present unless set explicitly.

        Additional information can be found in [RTCIceCandidate.usernameFragment](Web-API-RTCIceCandidate-usernameFragment--93f822194d.md).

### Return value

A newly-created [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) object.

If `candidateInfo` is provided, the new `RTCIceCandidate` is initialized as follows:

- Each member of the `RTCIceCandidate` object is initialized to the value of the property by the same name from `candidateInfo`.
  This includes the [candidate](Web-API-RTCIceCandidate-candidate--4c2cff5816.md), [sdpMid](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/sdpMid), [sdpMLineIndex](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/sdpMLineIndex), and [usernameFragment](Web-API-RTCIceCandidate-usernameFragment--93f822194d.md) properties.
- The `candidate` string (which is SDP text) is parsed; each property found is stored in the corresponding field in the `RTCIceCandidate`.
  If any of the fields is invalid, parsing of the string silently aborts without throwing an exception.
  The default value of `candidate` is the empty string, which indicates that the candidate is an "end-of-candidates" message.
- The following fields are initialized to `null` if they are not included in the [RTCIceCandidate.candidate](Web-API-RTCIceCandidate-candidate--4c2cff5816.md) property:
  [foundation](Web-API-RTCIceCandidate-foundation--66b4ed52ee.md),
  [component](Web-API-RTCIceCandidate-component--5c87b1fa97.md),
  [priority](Web-API-RTCIceCandidate-priority--6aa22a8297.md), [address](Web-API-RTCIceCandidate-address--4782440c74.md), [protocol](Web-API-RTCIceCandidate-protocol--1f157ba44f.md),
  [port](Web-API-RTCIceCandidate-port--ca6f1aa245.md), [type](Web-API-RTCIceCandidate-type--3578e4955b.md), [tcpType](Web-API-RTCIceCandidate-tcpType--2c8d4932d7.md),
  [relatedAddress](Web-API-RTCIceCandidate-relatedAddress--6a89c9101e.md), and [relatedPort](Web-API-RTCIceCandidate-relatedPort--3eb3f45b35.md).

> [!NOTE]
> Parsing of the `candidate` string is performed using the [candidate-attribute grammar](https://w3c.github.io/webrtc-pc/#candidate-attribute-grammar) from the WebRTC Specification.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the specified `candidateInfo` has values of `null` in **both** the `sdpMid` and `sdpMLineIndex` properties.

## Usage notes

This constructor does not do complete validation of the specified `candidateInfo` object or string.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/RTCIceCandidate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/RTCIceCandidate)

## See also

- [Introduction to WebRTC protocols](Web-API-WebRTC_API-Protocols--39587c685a.md)
- [WebRTC connectivity](Web-API-WebRTC_API-Connectivity--f0252c1622.md)
- [Lifetime of a WebRTC session](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md)
- [Signaling and video calling](Web-API-WebRTC_API-Signaling_and_video_calling--6fe5a2c1cc.md)
