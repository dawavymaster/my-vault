---
title: 'MDN — RTCPeerConnection: setConfiguration() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/setConfiguration
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e6c02ad99d6700ddad7536037157f42a2b84195de281a7cdd798356dee943806
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 490
---

# MDN — RTCPeerConnection: setConfiguration() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: RTCPeerConnection() constructor](Web-API-RTCPeerConnection-RTCPeerConnection--60200b9f8d.md) · [RTCPeerConnection: getConfiguration() method](Web-API-RTCPeerConnection-getConfiguration--04193ced66.md) · [RTCPeerConnection: restartIce() method](Web-API-RTCPeerConnection-restartIce--c200efe10d.md) · [RTCPeerConnection: setLocalDescription() method](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/setConfiguration) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/setconfiguration/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/setconfiguration/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCPeerConnection.setConfiguration`

## Reference text

The **`setConfiguration()`** method of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface sets the current configuration of the connection based on the values included in the specified object.
This lets you change the ICE servers used by the connection and which transport policies to use.

The most common use case for this method (and even then, probably not a very common use case) is to replace the set of ICE servers to be used. Two potential scenarios in which this might be done:

- The [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) was instantiated without specifying any ICE servers.
  If, for example, the [RTCPeerConnection()](Web-API-RTCPeerConnection-RTCPeerConnection--60200b9f8d.md) constructor was called with no parameters, you would have to then call `setConfiguration()` to add ICE servers before ICE negotiation could begin.
- Renegotiation of the connection is needed, and a different set of ICE servers needs to be used for some reason.
  Perhaps the user has moved into a new region, so using new regional ICE servers is necessary, for example.
  In this situation, one might call `setConfiguration()` to switch to new regional ICE servers, then initiate an [ICE restart](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md).

> [!NOTE]
> You cannot change the identity information for a connection once it's already been set.

## Syntax

```js-nolint
setConfiguration(configuration)
```

### Parameters

- `configuration`
  - : An object which provides the options to be set.
    The changes are not additive; instead, the new values completely replace the existing ones.
    See [`RTCPeerConnection()`](Web-API-RTCPeerConnection-RTCPeerConnection--60200b9f8d.md) for more information on what options are allowed.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidAccessError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if one or more of the URLs specified in `configuration.iceServers` is a [TURN](https://developer.mozilla.org/en-US/docs/Glossary/TURN) server, but complete login information is not provided (that is, either the `username` or `credential` is missing, or if `credentialType` is `"password"` and `credential` is not a string).
    This prevents successful login to the server.
- `InvalidModificationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `configuration` includes changed identity information, but the connection already has identity information specified.
    This happens if `configuration.alwaysNegotiateDataChannels`, `configuration.peerIdentity`, or `configuration.certificates` are set and their values differ from the current configuration.
    This may also be thrown if there are changes to `configuration.bundlePolicy` or `configuration.rtcpMuxPolicy`, or to `configuration.iceCandidatePoolSize` when [RTCPeerConnection.setLocalDescription()](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md) has already been called.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) is closed.
- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `configuration.iceServers` contains no URLs or if one of the values in the list is invalid.
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `configuration.iceServers` contains a URL with a scheme that is not supported.

## Example

In this example, it has already been determined that ICE restart is needed, and that negotiation needs to be done using a different ICE server.

```js
const restartConfig = {
  iceServers: [
    {
      urls: "turn:asia.turn-server.net",
      username: "allie@oopcode.com",
      credential: "topsecretpassword",
    },
  ],
};

myPeerConnection.setConfiguration(restartConfig);

myPeerConnection.restartIce();

myPeerConnection
  .createOffer() // restartIce() causes iceRestart to be set true
  .then((offer) => myPeerConnection.setLocalDescription(offer))
  .then(() => {
    // send the offer to the other peer using the signaling server
  })
  .catch(window.reportError);
```

First, a new object is created, `restartConfig`, specifying the new ICE server and its credentials.
This is then passed into `setConfiguration()`.
ICE negotiation is restarted by calling [restartIce()](Web-API-RTCPeerConnection-restartIce--c200efe10d.md), which causes the next offer created to include the new ICE server information.
From there, we handle the process as usual, by setting the local description to the returned offer and then sending that offer to the other peer.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/setConfiguration)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/setConfiguration)

## See also

- [RTCPeerConnection.getConfiguration()](Web-API-RTCPeerConnection-getConfiguration--04193ced66.md)
- [RTCPeerConnection()](Web-API-RTCPeerConnection-RTCPeerConnection--60200b9f8d.md)
- [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)
