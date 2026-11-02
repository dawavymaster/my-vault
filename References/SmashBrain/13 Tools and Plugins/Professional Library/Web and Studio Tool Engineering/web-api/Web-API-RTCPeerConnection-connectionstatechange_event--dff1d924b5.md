---
title: 'MDN — RTCPeerConnection: connectionstatechange event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/connectionstatechange_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 76e36ad790d9de62f2141c20f2149b04d68b95683a2d14e0de3cb82766aa2eac
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — RTCPeerConnection: connectionstatechange event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: connectionState property](Web-API-RTCPeerConnection-connectionState--538346f75f.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/connectionstatechange_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/connectionstatechange_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/connectionstatechange_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.RTCPeerConnection.connectionstatechange_event`

## Reference text

The **`connectionstatechange`** event is sent to the `onconnectionstatechange` event handler on an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) object after a new track has been added to an [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) which is part of the connection.
The new connection state can be found in [connectionState](Web-API-RTCPeerConnection-connectionState--538346f75f.md), and is one of the string values: `new`, `connecting`, `connected`, `disconnected`, `failed`, or `closed`.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("connectionstatechange", (event) => { })

onconnectionstatechange = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Examples

For an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) named `peerConnection`, this example uses [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) to handle changes to the connectivity of the WebRTC session.
It calls an app-defined function called `setOnlineStatus()` to update a status display.

```js
peerConnection.addEventListener("connectionstatechange", (event) => {
  switch (peerConnection.connectionState) {
    case "new":
    case "connecting":
      setOnlineStatus("Connecting…");
      break;
    case "connected":
      setOnlineStatus("Online");
      break;
    case "disconnected":
      setOnlineStatus("Disconnecting…");
      break;
    case "closed":
      setOnlineStatus("Offline");
      break;
    case "failed":
      setOnlineStatus("Error");
      break;
    default:
      setOnlineStatus("Unknown");
      break;
  }
});
```

You can also create a handler for the `connectionstatechange` event using the `RTCPeerConnection.onconnectionstatechange` property:

```js
peerConnection.onconnectionstatechange = (ev) => {
  switch (peerConnection.connectionState) {
    case "new":
    case "connecting":
      setOnlineStatus("Connecting…");
      break;
    // …
    default:
      setOnlineStatus("Unknown");
      break;
  }
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/connectionstatechange_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/connectionstatechange_event)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [WebRTC connectivity](Web-API-WebRTC_API-Connectivity--f0252c1622.md)
- [Lifetime of a WebRTC session](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md)
- [RTCPeerConnection.connectionState](Web-API-RTCPeerConnection-connectionState--538346f75f.md)
