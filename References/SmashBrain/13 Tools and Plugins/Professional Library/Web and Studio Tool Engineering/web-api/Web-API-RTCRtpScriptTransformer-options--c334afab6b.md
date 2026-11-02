---
title: 'MDN — RTCRtpScriptTransformer: options property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer/options
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f2e4d5cb5e896e43bc28d78864c47ca0f0cd22b2df1b44a71bd514fa9b748dca
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 651
---

# MDN — RTCRtpScriptTransformer: options property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Channel Messaging API](Web-API-Channel_Messaging_API--46f7d13a68.md) · [DedicatedWorkerGlobalScope: rtctransform event](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) · [MessageChannel: port2 property](Web-API-MessageChannel-port2--f4225835c8.md) · [MessagePort: message event](Web-API-MessagePort-message_event--9daffdfb7f.md) · [MessagePort: postMessage() method](Web-API-MessagePort-postMessage--0762cebfde.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer/options) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpscripttransformer/options/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpscripttransformer/options/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCRtpScriptTransformer.options`

## Reference text

The **`options`** read-only property of the [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md) interface returns the object that was (optionally) passed as the second argument [during construction](Web-API-RTCRtpScriptTransform-RTCRtpScriptTransform--bbd05d3019.md) of the corresponding [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md).

## Value

An object.

## Description

The simplest use of options is for the main thread to indicate whether the corresponding [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) is to be added to the WebRTC sender or receiver pipeline. This is important if the same worker is used for processing both incoming and outgoing encoded frames, as it allows code to determine what transform should be applied to the frames.

Options can also be used to send/transfer the second port of a [message channel](Web-API-Channel_Messaging_API--46f7d13a68.md) to the worker-side transform.
This channel can then be used to send dynamic information to a transform stream, such as when encryption keys are changed or added.
Note that you might also send messages to the transform using [Worker.postMessage()](Web-API-Worker-postMessage--ae9f29577b.md), but you would then have to appropriately redirect the messages if the worker is used in different contexts (while a message port option provides a direct channel for a specific transform).

## Examples

### How to indicate the current WebRTC pipeline

[RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md) is constructed with a particular [Worker](Web-API-Worker--631c914a06.md) and options, and then inserted into either the WebRTC outgoing or incoming pipeline by assigning it to [RTCRtpSender.transform](Web-API-RTCRtpSender-transform--dd56f1f8e7.md) or [RTCRtpReceiver.transform](Web-API-RTCRtpReceiver-transform--71668ef32d.md), respectively.
If the same worker is used in the transforms for the incoming and outgoing pipeline, then you need to supply options in the constructor to indicate whether encoded frames to be transformed are incoming or outgoing.

The example below shows how this might be done for a `RTCRtpScriptTransform` added to the sender pipeline after adding a track to the peer connection ([RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)), and then adding another transform to the receiver pipeline when a track is received.

```js
// videoSender is an RTCRtpSender.
const videoSender = peerConnection.addTrack(track, mediaStream);
videoSender.transform = new RTCRtpScriptTransform(worker, {
  name: "senderTransform",
});
```

```js
peerConnection.ontrack = (event) => {
  // event.receiver is an RTCRtpReceiver
  event.receiver.transform = new RTCRtpScriptTransform(worker, {
    someOption: "receiverTransform",
  });
};
```

In each case above we supply an object with a different value for the option object's `name` property, which indicates the pipeline that the transform was added to.
Note that the names and values of properties in `options` is arbitrary: what matters is that the main thread and worker thread both know what properties and values are used.

The following code how the passed options are used in the worker.
First we implement a handler for the [rtctransform](Web-API-DedicatedWorkerGlobalScope-rtctransform_event--baf575602b.md) event, which is fired at the global worker object on construction of the corresponding [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md), and when new frames are enqueued for processing.
`event.transformer` is a [RTCRtpScriptTransformer](Web-API-RTCRtpScriptTransformer--9161b84a2a.md) that has a `readable`, `writable`, and `options` property.

```js
addEventListener("rtctransform", (event) => {
  let transform;
  // Select a transform based on passed options
  if (event.transformer.options.name === "senderTransform")
    transform = createSenderTransform(); // A TransformStream
  else if (event.transformer.options.name === "receiverTransform")
    transform = createReceiverTransform(); // A TransformStream
  else return;

  // Pipe frames from the readable to writeable through TransformStream
  event.transformer.readable
    .pipeThrough(transform)
    .pipeTo(event.transformer.writable);
});
```

The code creates a different [TransformStream](Web-API-TransformStream--11290d7e0d.md) to process outgoing and incoming frames, using `createSenderTransform()` or `createReceiverTransform()`, based on the passed options (it then pipes frames from the `readable`, through the selected `TransformStream`, to the `writable`).

### Passing a message port to a transform

This example shows how to create a [message channel](Web-API-Channel_Messaging_API--46f7d13a68.md) and transfer one of its ports to the WebRTC encoded transform running in the worker. This main thread can then send and transfer objects and messages to the transformer running in the worker after construction, and vice versa.

The code below first creates a [MessageChannel](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel) and then constructs a `RTCRtpScriptTransform` passing the [port2](Web-API-MessageChannel-port2--f4225835c8.md) value as a property in the options argument.
The port is also included in the array passed as the third constructor argument, so that it is transferred into the worker context.

```js
const channel = new MessageChannel();

const transform = new RTCRtpScriptTransform(
  worker,
  { purpose: "encrypter", port: channel.port2 },
  [channel.port2],
);
```

The worker can then get the port from the `rtctransform` event fired at the global worker object.

```js
let messagePort;
addEventListener("rtctransform", (event) => {
  messagePort = event.transformer.options.port;
  // … other transformer code
});
```

Code in each end of the channel can send and transfer objects to the other end using [MessagePort.postMessage()](Web-API-MessagePort-postMessage--0762cebfde.md), and listen for incoming messages using its [message](Web-API-MessagePort-message_event--9daffdfb7f.md) event.

For example, assuming we had an encryption key in a [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) typed array named `encryptionKey`, we could transfer it from the main thread to the worker as shown:

```js
const encryptionKeyBuffer = encryptionKey.buffer;
channel.port1.postMessage(encryptionKeyBuffer, [encryptionKeyBuffer]);
```

The worker would listen for the `message` event to get the key:

```js
messagePort.addEventListener("message", (event) => {
  const encryptionKeyBuffer = event.data;
  // … Use the encryptionKeyBuffer for encryption or any other purpose
});
```

See [message channel](Web-API-Channel_Messaging_API--46f7d13a68.md) for more information and examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer/options)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpScriptTransformer/options)

## See also

- [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md)
