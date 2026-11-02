---
title: 'MDN — RTCDataChannel: message event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/message_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 82dc610028bfdfc2424bc0d42cee7c5a74c8f85a4bb7f4b47ee64b45ce9122f1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 189
---

# MDN — RTCDataChannel: message event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [MessageEvent](Web-API-MessageEvent--5a85075934.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCDataChannel: close event](Web-API-RTCDataChannel-close_event--15691a96ab.md) · [RTCDataChannel: error event](Web-API-RTCDataChannel-error_event--a2139e54a0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/message_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/message_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/message_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.RTCDataChannel.message_event`

## Reference text

The WebRTC **`message`** event is sent to the `onmessage` event handler on an [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) object when a message has been received from the remote peer.

> [!NOTE]
> The `message` event uses as its event object type the [MessageEvent](Web-API-MessageEvent--5a85075934.md) interface defined by the HTML specification.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("message", (event) => { })

onmessage = (event) => { }
```

## Event type

A [MessageEvent](Web-API-MessageEvent--5a85075934.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/message_event)

## Examples

For a given [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md), `dc`, created for a peer connection using its [createDataChannel()](Web-API-RTCPeerConnection-createDataChannel--7950725b08.md) method, this code sets up a handler for incoming messages and acts on them by adding the data contained within the message to the current document as a new [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) (paragraph) element.

```js
dc.addEventListener("message", (event) => {
  let newParagraph = document.createElement("p");
  let textNode = document.createTextNode(event.data);
  newParagraph.appendChild(textNode);

  document.body.appendChild(newParagraph);
});
```

We first create the new paragraph element and add the message data to it as a new text node. Then we append the new paragraph to the end of the document's body.

You can also use an `RTCDataChannel` object's `onmessage` event handler property to set the event handler:

```js
dc.onmessage = (event) => {
  let newParagraph = document.createElement("p");
  let textNode = document.createTextNode(event.data);
  newParagraph.appendChild(textNode);

  document.body.appendChild(newParagraph);
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/message_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/message_event)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [A simple RTCDataChannel example](Web-API-WebRTC_API-Simple_RTCDataChannel_sample--76cf895c2b.md)
- Related events: [open](Web-API-RTCDataChannel-open_event--1a8744f78c.md), [close](Web-API-RTCDataChannel-close_event--15691a96ab.md), and [error](Web-API-RTCDataChannel-error_event--a2139e54a0.md)
- [RTCDataChannel.send()](Web-API-RTCDataChannel-send--1c090b4f40.md)
