---
title: MDN — Channel Messaging API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Channel_Messaging_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0bdc9c33913df091048003f15bed66a81569f16a4154735f5fc4ebbfdd5d7697
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 373
---

# MDN — Channel Messaging API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Broadcast Channel API](Web-API-Broadcast_Channel_API--ab43ebaba9.md) · [Using channel messaging](Web-API-Channel_Messaging_API-Using_channel_messaging--7200b9b5e7.md) · [MessageChannel: port2 property](Web-API-MessageChannel-port2--f4225835c8.md) · [MessagePort](Web-API-MessagePort--5fbb540541.md) · [MessagePort: message event](Web-API-MessagePort-message_event--9daffdfb7f.md) · [MessagePort: postMessage() method](Web-API-MessagePort-postMessage--0762cebfde.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Channel_Messaging_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/channel_messaging_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/channel_messaging_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.MessageChannel', 'api.MessagePort']`
- spec-urls: `https://html.spec.whatwg.org/multipage/web-messaging.html#channel-messaging`

## Reference text

[MDN DefaultAPISidebar — Channel Messaging API](https://developer.mozilla.org/en-US/docs/Web/API/Channel_Messaging_API) *[worker availability: see upstream page]*

The **Channel Messaging API** allows two separate scripts running in different browsing contexts attached to the same document (e.g., two IFrames, or the main document and an IFrame, two documents via a [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md), or two workers) to communicate directly, passing messages between one another through two-way channels (or pipes) with a port at each end.

## Concepts and usage

A message channel is created using the [MessageChannel()](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel/MessageChannel) constructor. Once created, the two ports of the channel can be accessed through the [MessageChannel.port1](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel/port1) and [MessageChannel.port2](Web-API-MessageChannel-port2--f4225835c8.md) properties (which both return [MessagePort](Web-API-MessagePort--5fbb540541.md) objects.) The app that created the channel uses `port1`, and the app at the other end of the port uses `port2` — you send a message to `port2`, and transfer the port over to the other browsing context using [window.postMessage](Web-API-Window-postMessage--9e3b12bb0e.md) along with two arguments (the message to send, and the object to transfer ownership of, in this case the port itself.)

When these transferable objects are transferred, they are no longer usable on the context they previously belonged to. A port, after it is sent, can no longer be used by the original context.

The other browsing context can listen for the message using [onmessage](Web-API-MessagePort-message_event--9daffdfb7f.md), and grab the contents of the message using the event's `data` attribute. You could then respond by sending a message back to the original document using [MessagePort.postMessage](Web-API-MessagePort-postMessage--0762cebfde.md).

When you want to stop sending messages down the channel, you can invoke [MessagePort.close](https://developer.mozilla.org/en-US/docs/Web/API/MessagePort/close) to close the ports.

Find out more about how to use this API in [Using channel messaging](Web-API-Channel_Messaging_API-Using_channel_messaging--7200b9b5e7.md).

## Interfaces

- [MessageChannel](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel)
  - : Creates a new message channel to send messages across.
- [MessagePort](Web-API-MessagePort--5fbb540541.md)
  - : Controls the ports on the message channel, allowing sending of messages from one port and listening out for them arriving at the other.

## Examples

- We have published a [channel messaging basic demo](https://github.com/mdn/dom-examples/tree/main/channel-messaging-basic) on GitHub ([run it live too](https://mdn.github.io/dom-examples/channel-messaging-basic/)), which shows a really simple single message transfer between a page and an embedded [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md).
- You can also see a [multimessaging demo](https://github.com/mdn/dom-examples/tree/main/channel-messaging-multimessage) ([run this live](https://mdn.github.io/dom-examples/channel-messaging-multimessage/)), which shows a slightly more complex setup that can send multiple messages between main page and IFrame.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Channel_Messaging_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Channel_Messaging_API)

## See also

- [Using channel messaging](Web-API-Channel_Messaging_API-Using_channel_messaging--7200b9b5e7.md)
- [Web Workers API](Web-API-Web_Workers_API--375311b38e.md)
- [Broadcast Channel API](Web-API-Broadcast_Channel_API--ab43ebaba9.md)
