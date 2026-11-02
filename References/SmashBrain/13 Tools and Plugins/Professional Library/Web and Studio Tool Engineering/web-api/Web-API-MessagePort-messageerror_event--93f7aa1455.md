---
title: 'MDN — MessagePort: messageerror event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MessagePort/messageerror_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9c81d69130f963cc45a7982a9479fc7905a319c7db78ca503d8e62d7247df169
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 200
---

# MDN — MessagePort: messageerror event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using channel messaging](Web-API-Channel_Messaging_API-Using_channel_messaging--7200b9b5e7.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [MessageEvent](Web-API-MessageEvent--5a85075934.md) · [MessagePort](Web-API-MessagePort--5fbb540541.md) · [MessagePort: message event](Web-API-MessagePort-message_event--9daffdfb7f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MessagePort/messageerror_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/messageport/messageerror_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/messageport/messageerror_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.MessagePort.messageerror_event`

## Reference text

*[worker availability: see upstream page]*

The **`messageerror`** event is fired on a [MessagePort](Web-API-MessagePort--5fbb540541.md) object when it receives a message that can't be deserialized.

This event is not cancellable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("messageerror", (event) => { })

onmessageerror = (event) => { }
```

## Event type

A [MessageEvent](Web-API-MessageEvent--5a85075934.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MessagePort/messageerror_event)

## Examples

### Attempting to share memory

A common cause of `messageerror` events is attempting to send a [SharedArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md) object, or a buffer view backed by one, across [agent clusters](../web-javascript/Web-JavaScript-Reference-Execution_model--63ab8b6c73.md). For example, a window is not in the same agent cluster as a shared worker it created, so suppose the page runs the following code:

```js
const worker = new SharedWorker("worker.js");
worker.port.start();
worker.port.addEventListener("message", (event) => {
  worker.port.postMessage(new SharedArrayBuffer(1024));
});
```

And `worker.js` contains the following code:

```js
self.addEventListener("connect", (event) => {
  console.log("Hello");
  const port = event.ports[0];
  port.start();
  port.postMessage("Port connected");
  port.addEventListener("messageerror", (event) => {
    console.log("Message error");
  });
});
```

Then the shared worker will receive a `messageerror` event when it tries to deserialize the message sent from the window.

> [!NOTE]
> You can use browser devtools to debug your SharedWorker, by entering a URL in your browser address bar to access the devtools workers inspector; for example, in Chrome, the URL `chrome://inspect/#workers`, and in Firefox, the URL `about:debugging#workers`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MessagePort/messageerror_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MessagePort/messageerror_event)

## See also

- Related events: [`message`](Web-API-MessagePort-message_event--9daffdfb7f.md).
- [Using channel messaging](Web-API-Channel_Messaging_API-Using_channel_messaging--7200b9b5e7.md)
