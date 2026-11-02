---
title: 'MDN — RTCPeerConnection: peerIdentity property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/peerIdentity
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8228c41b9c92fb994d8aa753e95cf86442026a7ab9c6c469650cfcb57b234ab8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 233
---

# MDN — RTCPeerConnection: peerIdentity property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: setRemoteDescription() method](Web-API-RTCPeerConnection-setRemoteDescription--218d180d81.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/peerIdentity) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/peeridentity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/peeridentity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCPeerConnection.peerIdentity`

## Reference text

The **`peerIdentity`** read-only property of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface returns a JavaScript [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to an [RTCIdentityAssertion](https://developer.mozilla.org/en-US/docs/Web/API/RTCIdentityAssertion) which contains a string identifying the remote peer.
Once this promise resolves successfully, the resulting identity is the **target peer identity** and cannot change for the duration of the connection.

## Value

A JavaScript [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves to an [RTCIdentityAssertion](https://developer.mozilla.org/en-US/docs/Web/API/RTCIdentityAssertion) that describes the remote peer's identity.

If an error occurs while attempting to validate an incoming identity assertion (that is, the information describing a peer's identity), the promise is rejected.
If there isn't already a target peer identity, `peerIdentity` is set to a newly created promise and the process begins again, until the process succeeds or no further attempts to authenticate occur.

> [!NOTE]
> The promise returned by [setRemoteDescription()](Web-API-RTCPeerConnection-setRemoteDescription--218d180d81.md) cannot resolve until any target peer identity that's been set is validated.
> If the identity hasn't been validated yet, the promise returned by `setRemoteDescription()` will be rejected.
> If there's no target peer identity, `setRemoteDescription()` doesn't need to wait for validation to occur before it resolves.

## Examples

In this example, a function, `getIdentityAssertion()`, is created which asynchronously waits for the peer's identity to be verified, then returns the identity to the caller.
If an error occurs and the promise is rejected, this logs the error to the console and returns `null` to the caller.

```js
let pc = new RTCPeerConnection();

// …

async function getIdentityAssertion(pc) {
  try {
    const identity = await pc.peerIdentity;
    return identity;
  } catch (err) {
    console.log("Error identifying remote peer: ", err);
    return null;
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/peerIdentity)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/peerIdentity)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
