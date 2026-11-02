---
title: 'MDN — RTCPeerConnection: createDataChannel() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/createDataChannel
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d8dd92fcceb193dbd277906afba1fe509c2e578c3c36989d0006f524ea628e19
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 645
---

# MDN — RTCPeerConnection: createDataChannel() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCDataChannel: message event](Web-API-RTCDataChannel-message_event--c49fe13d38.md) · [RTCDataChannel: open event](Web-API-RTCDataChannel-open_event--1a8744f78c.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: RTCPeerConnection() constructor](Web-API-RTCPeerConnection-RTCPeerConnection--60200b9f8d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/createDataChannel) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/createdatachannel/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/createdatachannel/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCPeerConnection.createDataChannel`

## Reference text

The **`createDataChannel()`** method of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface creates a new channel linked with the remote peer, over which any kind of data may be transmitted.
This can be useful for back-channel content, such as images, file transfer, text chat, game update packets, and so forth.

If the new data channel is the first one added to the connection, renegotiation is started by delivering a [negotiationneeded](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md) event.

You can avoid this renegotiation by setting `alwaysNegotiateDataChannels` to `true` in the [RTCPeerConnection()](Web-API-RTCPeerConnection-RTCPeerConnection--60200b9f8d.md) constructor. This specifies that the application negotiates data channels in the [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) offer before creating an [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md). As a result, you don't need to create a data channel before your first `createOffer()` call, or accept a second renegotiation.

## Syntax

```js-nolint
createDataChannel(label)
createDataChannel(label, options)
```

### Parameters

- `label`
  - : A human-readable name for the channel.
    This string may not be longer than 65,535 bytes.
- `options` *[optional]*
  - : An object providing configuration options for the data channel.
    It can contain the following fields:
    - `ordered` *[optional]*
      - : Indicates whether or not messages sent on the [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) are required to arrive at their destination in the same order in which they were sent (`true`), or if they're allowed to arrive out-of-order (`false`).
        **Default: `true`.**
    - `maxPacketLifeTime` *[optional]*
      - : The maximum number of milliseconds that attempts to transfer a message may take in unreliable mode.
        While this value is a 16-bit unsigned number, each user agent may clamp it to whatever maximum it deems appropriate.
        **Default: `null`.**
    - `maxRetransmits` *[optional]*
      - : The maximum number of times
        the user agent should attempt to retransmit a message which fails the first time in unreliable mode.
        While this value is a 16-bit unsigned number, each user agent may clamp it to whatever maximum it deems appropriate.
        **Default: `null`.**
    - `protocol` *[optional]*
      - : The name of the sub-protocol being used on the [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md), if any;
        otherwise, the empty string (`""`).
        **Default: empty string (`""`).**
        This string may not be longer than 65,535 _bytes_.
    - `negotiated` *[optional]*
      - : By default (`false`), data channels are negotiated in-band, where one side calls `createDataChannel`, and the other side listens to the [RTCDataChannelEvent](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelEvent) event using the [ondatachannel](Web-API-RTCPeerConnection-datachannel_event--19e11b55b9.md) event handler.
        Alternatively (`true`), they can be negotiated out of-band, where both sides call `createDataChannel` with an agreed-upon ID.
        **Default: `false`.**
    - `id` *[optional]*
      - : A 16-bit numeric ID for the channel;
        permitted values are 0 to 65534.
        If you don't include this option, the user agent will select an ID for you.

> [!NOTE]
> These options represent the script-settable subset of the properties on the [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) interface.

### Return value

A new [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) object with the specified `label`, configured using the options specified by `options` if that parameter is included; otherwise, the defaults listed above are established.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) is closed.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown in the following situations:
    - The label and/or protocol string is too long; these cannot be longer than 65,535 bytes (bytes, rather than characters).
    - The `id` is 65535. While this is a valid unsigned 16-bit value, it's not a permitted value for `id`.
- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if values were specified for both the `maxPacketLifeTime` and `maxRetransmits` options.
    You may specify a non-`null` value for only one of these.
- `ResourceInUse` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if an `id` was specified, but another [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) is already using the same value.
- `OperationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if either the specified `id` is already in use, or if no `id` was specified, the WebRTC layer was unable to automatically generate an ID because all IDs are in use.

## Examples

This example shows how to create a data channel and set up handlers for the [open](Web-API-RTCDataChannel-open_event--1a8744f78c.md) and [message](Web-API-RTCDataChannel-message_event--c49fe13d38.md) events to send and receive messages on it (For brevity, the example assumes onnegotiationneeded is set up).

```js
// Offerer side

const pc = new RTCPeerConnection(options);
const channel = pc.createDataChannel("chat");
channel.onopen = (event) => {
  channel.send("Hi you!");
};
channel.onmessage = (event) => {
  console.log(event.data);
};
```

```js
// Answerer side

const pc = new RTCPeerConnection(options);
pc.ondatachannel = (event) => {
  const channel = event.channel;
  channel.onopen = (event) => {
    channel.send("Hi back!");
  };
  channel.onmessage = (event) => {
    console.log(event.data);
  };
};
```

Alternatively, more symmetrical out-of-band negotiation can be used, using an agreed-upon id (0 here):

```js
// Both sides

const pc = new RTCPeerConnection(options);
const channel = pc.createDataChannel("chat", { negotiated: true, id: 0 });
channel.onopen = (event) => {
  channel.send("Hi!");
};
channel.onmessage = (event) => {
  console.log(event.data);
};
```

For a more thorough example showing how the connection and channel are established, see [A simple RTCDataChannel sample](Web-API-WebRTC_API-Simple_RTCDataChannel_sample--76cf895c2b.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/createDataChannel)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/createDataChannel)

## See also

- [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md)
- [A simple RTCDataChannel sample](Web-API-WebRTC_API-Simple_RTCDataChannel_sample--76cf895c2b.md)
- [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)
