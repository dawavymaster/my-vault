---
title: 'MDN — RTCDataChannel: id property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/id
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 77a045e31ead13189b8067917a2a4a844c418e5009f235d4f091d8a9164f90fd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 172
---

# MDN — RTCDataChannel: id property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCDataChannel: label property](Web-API-RTCDataChannel-label--2248a95d39.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: createDataChannel() method](Web-API-RTCPeerConnection-createDataChannel--7950725b08.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/id) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/id/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/id/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCDataChannel.id`

## Reference text

The read-only `RTCDataChannel` property
**`id`** returns an ID number (between 0 and 65,534) which
uniquely identifies the [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md). This ID is set at the
time the data channel is created, either by the user agent (if
[RTCDataChannel.negotiated](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/negotiated) is `false`) or by the site or app
script (if `negotiated` is `true`).

Each [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) can therefore have up to a theoretical maximum of
65,534 data channels on it, although the actual maximum may vary from browser to
browser.

## Value

An `unsigned short` value (that is, an integer between 0 and 65,535) which
uniquely identifies the data channel.

While the [label](Web-API-RTCDataChannel-label--2248a95d39.md) property doesn't have to be
unique, this ID number is guaranteed to be unique among all data channels. Additionally,
known implementations of WebRTC use the same ID on both peers. A unique ID makes it
easier for your code to do its own out-of-band data channel-related signaling.

This can be also useful for logging and debugging purposes.

## Example

```js
const pc = new RTCPeerConnection();
const dc = pc.createDataChannel("my channel");

console.log(`Channel id: ${dc.id}`);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/id)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/id)

## See also

- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
- [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md)
- [RTCPeerConnection.createDataChannel()](Web-API-RTCPeerConnection-createDataChannel--7950725b08.md)
