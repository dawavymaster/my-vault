---
title: 'MDN — MessagePort: message event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MessagePort/message_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0b91f51933a21f0928a3f10cad36d2d9bce6707dcfec08e910cf3b9ad95e6bb7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 178
---

# MDN — MessagePort: message event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using channel messaging](Web-API-Channel_Messaging_API-Using_channel_messaging--7200b9b5e7.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [MessageEvent](Web-API-MessageEvent--5a85075934.md) · [MessagePort](Web-API-MessagePort--5fbb540541.md) · [MessagePort: messageerror event](Web-API-MessagePort-messageerror_event--93f7aa1455.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MessagePort/message_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/messageport/message_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/messageport/message_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.MessagePort.message_event`

## Reference text

*[worker availability: see upstream page]*

The **`message`** event is fired on a [MessagePort](Web-API-MessagePort--5fbb540541.md) object when a message arrives on that channel.

This event is not cancellable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("message", (event) => { })

onmessage = (event) => { }
```

## Event type

A [MessageEvent](Web-API-MessageEvent--5a85075934.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MessagePort/message_event)

## Examples

Suppose a script creates a [`MessageChannel`](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel) and sends one of the ports to a different browsing context, such as another [`<iframe>`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), using code like this:

```js
const channel = new MessageChannel();
const myPort = channel.port1;
const targetFrame = window.top.frames[1];
const targetOrigin = "https://example.org";

const messageControl = document.querySelector("#message");
const channelMessageButton = document.querySelector("#channel-message");

channelMessageButton.addEventListener("click", () => {
  myPort.postMessage(messageControl.value);
});

targetFrame.postMessage("init", targetOrigin, [channel.port2]);
```

The target can receive the port and start listening for messages and message errors on it using code like this:

```js
window.addEventListener("message", (event) => {
  const myPort = event.ports[0];

  myPort.addEventListener("message", (event) => {
    received.textContent = event.data;
  });

  myPort.addEventListener("messageerror", (event) => {
    console.error(event.data);
  });

  myPort.start();
});
```

Note that the listener must call [`MessagePort.start()`](https://developer.mozilla.org/en-US/docs/Web/API/MessagePort/start) before any messages will be delivered to this port. This is only needed when using the [`addEventListener()`](Web-API-EventTarget-addEventListener--62919e8c7d.md) method: if the receiver uses `onmessage` instead, `start()` is called implicitly:

```js
window.addEventListener("message", (event) => {
  const myPort = event.ports[0];

  myPort.onmessage = (event) => {
    received.textContent = event.data;
  };

  myPort.onmessageerror = (event) => {
    console.error(event.data);
  };
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MessagePort/message_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MessagePort/message_event)

## See also

- Related events: [`messageerror`](Web-API-MessagePort-messageerror_event--93f7aa1455.md).
- [Using channel messaging](Web-API-Channel_Messaging_API-Using_channel_messaging--7200b9b5e7.md)
