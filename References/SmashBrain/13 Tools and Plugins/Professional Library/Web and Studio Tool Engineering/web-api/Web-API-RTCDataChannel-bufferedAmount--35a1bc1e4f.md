---
title: 'MDN — RTCDataChannel: bufferedAmount property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/bufferedAmount
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 801893fc8f4cc34c9b546b8e5a15bb389758b72a6a5ecf6e20fda50de2fe4d68
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 266
---

# MDN — RTCDataChannel: bufferedAmount property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCDataChannel: bufferedAmountLowThreshold property](Web-API-RTCDataChannel-bufferedAmountLowThreshold--e3fc457642.md) · [RTCDataChannel: bufferedamountlow event](Web-API-RTCDataChannel-bufferedamountlow_event--36bb0378d6.md) · [RTCDataChannel: send() method](Web-API-RTCDataChannel-send--1c090b4f40.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md) · [Using WebRTC data channels](Web-API-WebRTC_API-Using_data_channels--1173e90511.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/bufferedAmount) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/bufferedamount/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/bufferedamount/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCDataChannel.bufferedAmount`

## Reference text

The read-only `RTCDataChannel` property
**`bufferedAmount`** returns the number of bytes of data
currently queued to be sent over the data channel. The queue may build up as a
result of calls to the [send()](Web-API-RTCDataChannel-send--1c090b4f40.md) method. This only
includes data buffered by the user agent itself; it doesn't include any framing overhead
or buffering done by the operating system or network hardware.

The user agent may implement the process of actually sending data in any way it
chooses; this may be done periodically during the event loop or truly asynchronously. As
messages are actually sent, this value is reduced accordingly.

> [!NOTE]
> Closing the data channel doesn't reset this count, even though the user agent purges
> the queued messages. However, even after closing the channel, attempts to send
> messages continue to add to the `bufferedAmount` value, even though the
> messages are neither sent nor buffered.

Whenever this value decreases to fall to or below the value specified in the
[bufferedAmountLowThreshold](Web-API-RTCDataChannel-bufferedAmountLowThreshold--e3fc457642.md)
property, the user agent fires the [bufferedamountlow](Web-API-RTCDataChannel-bufferedamountlow_event--36bb0378d6.md) event. This event may
be used, for example, to implement code which queues more messages to be sent whenever
there's room to buffer them.

## Value

The number of bytes of data currently queued to be sent over the data channel but have
not yet been sent.

## Example

The snippet below includes a function which changes the contents of a block with the ID
"bufferSize" to a string indicating the number of bytes currently buffered on an
[RTCDataChannel](Web-API-RTCDataChannel--672000652b.md).

```js
const dc = peerConnection.createDataChannel("File Transfer");

// …

function showBufferedAmount(channel) {
  const el = document.getElementById("bufferSize");

  el.innerText = `${channel.bufferedAmount} bytes`;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/bufferedAmount)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/bufferedAmount)

## See also

- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
- [Using WebRTC data channels](Web-API-WebRTC_API-Using_data_channels--1173e90511.md)
- [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md)
- [RTCDataChannel.bufferedAmountLowThreshold](Web-API-RTCDataChannel-bufferedAmountLowThreshold--e3fc457642.md)
- [bufferedamountlow](Web-API-RTCDataChannel-bufferedamountlow_event--36bb0378d6.md) event
