---
title: 'MDN — RTCDataChannel: label property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/label
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8054519344bdcc062fe3590c84d797756661d1537333df243ad4e0291f0200f9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 176
---

# MDN — RTCDataChannel: label property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCDataChannel: id property](Web-API-RTCDataChannel-id--c7b233aff4.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: createDataChannel() method](Web-API-RTCPeerConnection-createDataChannel--7950725b08.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/label) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/label/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/label/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCDataChannel.label`

## Reference text

The read-only `RTCDataChannel` property **`label`**
returns a string containing a name describing the data channel. These
labels are not required to be unique.

You may use the label as you wish; you could use it to identify all the channels that
are being used for the same purpose, by giving them all the same name. Or you could give
each channel a unique label for tracking purposes. It's entirely up to the design
decisions made when building your site or app.

A unique ID can be found in the [id](Web-API-RTCDataChannel-id--c7b233aff4.md) property.

> [!NOTE]
> A data channel's label is set when the channel is created by calling
> [RTCPeerConnection.createDataChannel()](Web-API-RTCPeerConnection-createDataChannel--7950725b08.md). It cannot be changed after that.

## Value

A string identifier assigned by the website or app when the data channel was created,
as specified when [RTCPeerConnection.createDataChannel()](Web-API-RTCPeerConnection-createDataChannel--7950725b08.md) was called to
create the channel.

## Example

This sample creates a data channel on an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md), then, some
time later, sets the content of a UI element to display the channel's name.

```js
const pc = new RTCPeerConnection();
const dc = pc.createDataChannel("my channel");

// …

document.getElementById("channel-name").appendChild(
  Object.assign(document.createElement("span"), {
    className: "channelName",
    textContent: dc.label,
  }),
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/label)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/label)

## See also

- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
- [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md)
- [RTCDataChannel.id](Web-API-RTCDataChannel-id--c7b233aff4.md)
- [RTCPeerConnection.createDataChannel()](Web-API-RTCPeerConnection-createDataChannel--7950725b08.md)
