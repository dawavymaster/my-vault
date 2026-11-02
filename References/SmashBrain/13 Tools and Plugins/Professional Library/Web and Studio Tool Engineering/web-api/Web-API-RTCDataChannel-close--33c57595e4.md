---
title: 'MDN — RTCDataChannel: close() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/close
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 80c74b6ad0e24250568a75a909a51cf3a52666ba8a343f75094dfb18efe30b58
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 177
---

# MDN — RTCDataChannel: close() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCDataChannel: close event](Web-API-RTCDataChannel-close_event--15691a96ab.md) · [RTCDataChannel: error event](Web-API-RTCDataChannel-error_event--a2139e54a0.md) · [RTCDataChannel: readyState property](Web-API-RTCDataChannel-readyState--3990cdc823.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/close) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/close/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/close/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCDataChannel.close`

## Reference text

The **`RTCDataChannel.close()`** method closes the
[RTCDataChannel](Web-API-RTCDataChannel--672000652b.md). Either peer is permitted to call this method to initiate
closure of the channel.

Closure of the data channel is not instantaneous. Most of the process of closing the
connection is handled asynchronously; you can detect when the channel has finished
closing by watching for a [close](Web-API-RTCDataChannel-close_event--15691a96ab.md) event on the data channel.

The sequence of events which occurs in response to this method being called:

1. [RTCDataChannel.readyState](Web-API-RTCDataChannel-readyState--3990cdc823.md) is set to `closing`.
2. A background task is established to handle the remainder of the steps below, and
   `close()` returns to the caller.
3. The transport layer deals with any buffered messages; the protocol layer decides
   whether to send them or discard them.
4. The underlying data transport is closed.
5. The [RTCDataChannel.readyState](Web-API-RTCDataChannel-readyState--3990cdc823.md) property is set to
   `closed`.
6. If the transport was closed with an error,
   the `RTCDataChannel` is sent
   an [error](Web-API-RTCDataChannel-error_event--a2139e54a0.md) event
   with its [name](https://developer.mozilla.org/en-US/docs/Web/API/DOMException/name) set to `NetworkError`.
7. A [close](Web-API-RTCDataChannel-close_event--15691a96ab.md) event is sent to the channel.

## Syntax

```js-nolint
close()
```

### Parameters

None.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

```js
const pc = new RTCPeerConnection();
const dc = pc.createDataChannel("my channel");

dc.onmessage = (event) => {
  console.log(`received: ${event.data}`);
  dc.close(); // We decided to close after the first received message
};

dc.onopen = () => {
  console.log("datachannel open");
};

dc.onclose = () => {
  console.log("datachannel close");
};

// Now negotiate the connection and so forth…
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/close)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/close)

## See also

- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
- [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md)
- [RTCDataChannel.readyState](Web-API-RTCDataChannel-readyState--3990cdc823.md)
- [close](Web-API-RTCDataChannel-close_event--15691a96ab.md) event
