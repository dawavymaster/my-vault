---
title: MDN — MessagePort
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MessagePort
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 20d4d102905914b410c055dfc191ebd79952c4ae0b57b51e4b999452d2d3a8b6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 218
---

# MDN — MessagePort

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Channel Messaging API](Web-API-Channel_Messaging_API--46f7d13a68.md) · [Using channel messaging](Web-API-Channel_Messaging_API-Using_channel_messaging--7200b9b5e7.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [MessageChannel: port2 property](Web-API-MessageChannel-port2--f4225835c8.md) · [MessagePort: message event](Web-API-MessagePort-message_event--9daffdfb7f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MessagePort) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/messageport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/messageport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MessagePort`

## Reference text

*[worker availability: see upstream page]*

The **`MessagePort`** interface of the [Channel Messaging API](Web-API-Channel_Messaging_API--46f7d13a68.md) represents one of the two ports of a [MessageChannel](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel), allowing messages to be sent from one port and listening out for them arriving at the other.

`MessagePort` is a [transferable object](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MessagePort)

## Instance methods

_Inherits methods from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)_.

- [postMessage()](Web-API-MessagePort-postMessage--0762cebfde.md)
  - : Sends a message from the port, and optionally, transfers ownership of objects to other browsing contexts.
- [start()](https://developer.mozilla.org/en-US/docs/Web/API/MessagePort/start)
  - : Starts the sending of messages queued on the port (only needed when using [EventTarget.addEventListener](Web-API-EventTarget-addEventListener--62919e8c7d.md); it is implied when using [onmessage](Web-API-MessagePort-message_event--9daffdfb7f.md)).
- [close()](https://developer.mozilla.org/en-US/docs/Web/API/MessagePort/close)
  - : Disconnects the port, so it is no longer active.

## Events

_Inherits events from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)_.

- [message](Web-API-MessagePort-message_event--9daffdfb7f.md)
  - : Fired when a `MessagePort` object receives a message.
- [messageerror](Web-API-MessagePort-messageerror_event--93f7aa1455.md)
  - : Fired when a `MessagePort` object receives a message that can't be deserialized.

## Example

In the following example, you can see a new channel being created using the [MessageChannel()](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel/MessageChannel) constructor.

When the IFrame has loaded, we register an [onmessage](Web-API-MessagePort-message_event--9daffdfb7f.md) handler for [MessageChannel.port1](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel/port1) and transfer [MessageChannel.port2](Web-API-MessageChannel-port2--f4225835c8.md) to the IFrame using the [window.postMessage](Web-API-Window-postMessage--9e3b12bb0e.md) method along with a message.

When a message is received back from the IFrame, the `onMessage` function outputs the message to a paragraph.

```js
const channel = new MessageChannel();
const output = document.querySelector(".output");
const iframe = document.querySelector("iframe");

// Wait for the iframe to load
iframe.addEventListener("load", onLoad);

function onLoad() {
  // Listen for messages on port1
  channel.port1.onmessage = onMessage;

  // Transfer port2 to the iframe
  iframe.contentWindow.postMessage("Hello from the main page!", "*", [
    channel.port2,
  ]);
}

// Handle messages received on port1
function onMessage(e) {
  output.innerHTML = e.data;
}
```

For a full working example, see our [channel messaging basic demo](https://github.com/mdn/dom-examples/tree/main/channel-messaging-basic) on GitHub ([run it live too](https://mdn.github.io/dom-examples/channel-messaging-basic/)).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MessagePort)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MessagePort)

## See also

- [Using channel messaging](Web-API-Channel_Messaging_API-Using_channel_messaging--7200b9b5e7.md)
