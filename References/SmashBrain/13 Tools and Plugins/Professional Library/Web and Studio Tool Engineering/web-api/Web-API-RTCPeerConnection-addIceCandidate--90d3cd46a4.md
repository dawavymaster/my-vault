---
title: 'MDN — RTCPeerConnection: addIceCandidate() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/addIceCandidate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 84bde0dbdec7be3585cd0749ae86ef86e50d4f444ca636a2cd6deb6b1fff3283
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1094
---

# MDN — RTCPeerConnection: addIceCandidate() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceCandidate: address property](Web-API-RTCIceCandidate-address--4782440c74.md) · [RTCIceCandidate: candidate property](Web-API-RTCIceCandidate-candidate--4c2cff5816.md) · [RTCIceCandidate: component property](Web-API-RTCIceCandidate-component--5c87b1fa97.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/addIceCandidate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/addicecandidate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/addicecandidate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCPeerConnection.addIceCandidate`

## Reference text

The **`addIceCandidate()`** method of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface adds a new remote candidate to the connection's remote description, which describes the state of the remote end of the connection.

When a website or app using [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) receives a new ICE candidate from the remote peer over its signaling channel, it delivers the newly-received candidate to the browser's [ICE](../glossary/Glossary-ICE--30f30bdbea.md) agent by calling **`RTCPeerConnection.addIceCandidate()`**.
This adds this new remote candidate to the `RTCPeerConnection`'s remote description, which describes the state of the remote end of the connection.

If the `candidate` parameter is missing or a value of `null` is given when calling `addIceCandidate()`, the added ICE candidate is an "end-of-candidates" indicator.
The same is the case if the value of the specified object's [candidate](Web-API-RTCIceCandidate-candidate--4c2cff5816.md) is either missing or an empty string (`""`), it signals that all remote candidates have been delivered.

The end-of-candidates notification is transmitted to the remote peer using a candidate with an a-line value of `end-of-candidates`.

During negotiation, your app will likely receive many candidates which you'll deliver to the ICE agent in this way, allowing it to build up a list of potential connection methods.
This is covered in more detail in the articles [WebRTC connectivity](Web-API-WebRTC_API-Connectivity--f0252c1622.md) and
[Signaling and video calling](Web-API-WebRTC_API-Signaling_and_video_calling--6fe5a2c1cc.md).

## Syntax

```js-nolint
addIceCandidate(candidate)

addIceCandidate(candidate, successCallback) // deprecated
addIceCandidate(candidate, successCallback, failureCallback) // deprecated
```

### Parameters

- `candidate` *[optional]*
  - : An [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) object, or an object that has the following properties:

    <!-- RTCIceCandidateInit in spec -->
    - `candidate` *[optional]*
      - : A string describing the properties of the candidate, taken directly from the [SDP](Web-API-WebRTC_API-Protocols--39587c685a.md) attribute `"candidate"`.
        The candidate string specifies the network connectivity information for the candidate.
        If the `candidate` is an empty string (`""`), the end of the candidate list has been reached; this candidate is known as the "end-of-candidates" marker.

        The syntax of the candidate string is described in [RFC 5245](https://www.rfc-editor.org/rfc/rfc5245.html).
        For an a-line (attribute line) that looks like this:

        ```plain
        a=candidate:4234997325 1 udp 2043278322 192.0.2.172 44323 typ host
        ```

        the corresponding `candidate` string's value will be:

        ```plain
        "candidate:4234997325 1 udp 2043278322 192.0.2.172 44323 typ host"`
        ```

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

    The method will throw a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) exception if both `sdpMid` and `sdpMLineIndex` are `null`.

    The contents of the object should be constructed from a message received over the signaling channel, describing a newly received ICE candidate that's ready to be delivered to the local ICE agent.

    If no `candidate` object is specified, or its value is `null`, an end-of-candidates signal is sent to the remote peer using the `end-of-candidates` a-line, formatted like this:

    ```plain
    a=end-of-candidates
    ```

### Deprecated parameters

In older code and documentation, you may see a callback-based version of this function.
This has been deprecated and its use is **strongly** discouraged.
You should update any existing code to use the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)-based version of `addIceCandidate()` instead.
The parameters for the older form of `addIceCandidate()` are described below, to aid in updating existing code.

- `successCallback` *[deprecated]*
  - : A function to be called when the ICE candidate has been successfully added.
    This function receives no input parameters and doesn't return a value.
- `failureCallback` *[deprecated]*
  - : A function to be called if attempting to add the ICE candidate fails.
    Receives as input a [DOMException](Web-API-DOMException--e2b088cb9e.md) object describing why failure occurred.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that is fulfilled when the candidate has been successfully added to the remote peer's description by the ICE agent.
The promise does not receive any input parameters.

### Exceptions

When an error occurs while attempting to add the ICE candidate, the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returned by this method is rejected, returning one of the errors below as the [name](https://developer.mozilla.org/en-US/docs/Web/API/DOMException/name) attribute in the specified [DOMException](Web-API-DOMException--e2b088cb9e.md) object passed to the rejection handler.

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Returned if the specified candidate's [sdpMid](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/sdpMid) and [sdpMLineIndex](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/sdpMLineIndex) are both `null`.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if the `RTCPeerConnection` currently has no remote peer established ([remoteDescription](Web-API-RTCPeerConnection-remoteDescription--742a20b300.md) is `null`).
- `OperationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned in one of the following situations:
    - The value specified for [sdpMid](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/sdpMid) is non-`null` and doesn't match the media description ID of any media description included within the [remoteDescription](Web-API-RTCPeerConnection-remoteDescription--742a20b300.md).
    - The specified value of [sdpMLineIndex](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/sdpMLineIndex) is greater than or equal to the number of media descriptions included in the remote description.
    - The specified [ufrag](Web-API-RTCIceCandidate-usernameFragment--93f822194d.md)
      doesn't match the `ufrag` field in any of the remote descriptions being considered.
    - One or more of the values in the [candidate](Web-API-RTCIceCandidate--4fed0f4188.md) string are invalid or could not be parsed.
    - Attempting to add the candidate fails for any reason.

## Examples

This code snippet shows how to signal ICE candidates across an arbitrary signaling channel.

```js
// This example assumes that the other peer is using a signaling channel as follows:
//
// pc.onicecandidate = (event) => {
//   if (event.candidate) {
//     signalingChannel.send(JSON.stringify({ice: event.candidate})); // "ice" is arbitrary
//   } else {
//     // All ICE candidates have been sent
//   }
// }

signalingChannel.onmessage = (receivedString) => {
  const message = JSON.parse(receivedString);
  if (message.ice) {
    // A typical value of ice here might look something like this:
    //
    // {candidate: "candidate:0 1 UDP 2122154243 192.0.2.43 53421 typ host", sdpMid: "0", …}
    //
    // Pass the whole thing to addIceCandidate:

    pc.addIceCandidate(message.ice).catch((e) => {
      console.log(`Failure during addIceCandidate(): ${e.name}`);
    });
  } else {
    // handle other things you might be signaling, like sdp
  }
};
```

The last candidate to be signaled this way by the remote peer will be a special candidate denoting end-of-candidates.
Out of interest, end-of-candidates may be manually indicated as follows:

```js
pc.addIceCandidate({ candidate: "" });
```

However, in most cases you won't need to look for this explicitly, since the events driving the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) will deal with it for you, sending the appropriate events.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/addIceCandidate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/addIceCandidate)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Signaling and video calling](Web-API-WebRTC_API-Signaling_and_video_calling--6fe5a2c1cc.md)
- [Introduction to WebRTC protocols](Web-API-WebRTC_API-Protocols--39587c685a.md)
- [WebRTC connectivity](Web-API-WebRTC_API-Connectivity--f0252c1622.md)
- [Lifetime of a WebRTC session](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md)
