---
title: MDN — MessageEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7da19fb8db80ca8b4e37ef87eb310c6a2b152747b55fb884ac9e5a93ce0a6a44
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 409
---

# MDN — MessageEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BroadcastChannel](Web-API-BroadcastChannel--d8b5b393dd.md) · [BroadcastChannel: postMessage() method](Web-API-BroadcastChannel-postMessage--5b6990cbf4.md) · [Broadcast Channel API](Web-API-Broadcast_Channel_API--ab43ebaba9.md) · [Channel Messaging API](Web-API-Channel_Messaging_API--46f7d13a68.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventSource](Web-API-EventSource--fdbc31ce4f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/messageevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/messageevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MessageEvent`

## Reference text

*[worker availability: see upstream page]*

The **`MessageEvent`** interface represents a message received by a target object.

This is used to represent messages in:

- [Server-sent events](Web-API-Server-sent_events--10884bcbe8.md) (see the [message](https://developer.mozilla.org/en-US/docs/Web/API/EventSource/message_event) event of [EventSource](Web-API-EventSource--fdbc31ce4f.md)).
- [Web sockets](Web-API-WebSockets_API--04504fba31.md) (see the [message](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/message_event) event of [WebSocket](Web-API-WebSocket--6fd54fcb38.md)).
- Cross-document messaging (see [Window.postMessage()](Web-API-Window-postMessage--9e3b12bb0e.md) and the [message](https://developer.mozilla.org/en-US/docs/Web/API/Window/message_event) event of [Window](Web-API-Window--0813be973f.md)).
- [Channel messaging](Web-API-Channel_Messaging_API--46f7d13a68.md) (see [MessagePort.postMessage()](Web-API-MessagePort-postMessage--0762cebfde.md) and the [message](Web-API-MessagePort-message_event--9daffdfb7f.md) event of [MessagePort](Web-API-MessagePort--5fbb540541.md)).
- Cross-worker/document messaging (see the above two entries, but also [Worker.postMessage()](Web-API-Worker-postMessage--ae9f29577b.md), the [message](https://developer.mozilla.org/en-US/docs/Web/API/Worker/message_event) event of [Worker](Web-API-Worker--631c914a06.md), the [message](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/message_event) event of [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md), etc.)
- [Broadcast channels](Web-API-Broadcast_Channel_API--ab43ebaba9.md) (see [BroadcastChannel.postMessage()](Web-API-BroadcastChannel-postMessage--5b6990cbf4.md) and the [message](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel/message_event) event of [BroadcastChannel](Web-API-BroadcastChannel--d8b5b393dd.md)).
- WebRTC data channels (see the [message](Web-API-RTCDataChannel-message_event--c49fe13d38.md) event of [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md)).

The action triggered by this event is defined in a function set as the event handler for the relevant `message` event.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent)

## Constructor

- [MessageEvent()](Web-API-MessageEvent-MessageEvent--3d211d1577.md)
  - : Creates a new `MessageEvent`.

## Instance properties

_This interface also inherits properties from its parent, [Event](Web-API-Event--dafe6b375e.md)._

- [MessageEvent.data](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/data) *[read-only]*
  - : The data sent by the message emitter.
- [MessageEvent.origin](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/origin) *[read-only]*
  - : A string representing the origin of the message emitter.
- [MessageEvent.lastEventId](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/lastEventId) *[read-only]*
  - : A string representing a unique ID for the event.
- [MessageEvent.source](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/source) *[read-only]*
  - : A `MessageEventSource` (which can be a [WindowProxy](https://developer.mozilla.org/en-US/docs/Glossary/WindowProxy), [MessagePort](Web-API-MessagePort--5fbb540541.md), or [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) object) representing the message emitter.
- [MessageEvent.ports](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/ports) *[read-only]*
  - : An array of [MessagePort](Web-API-MessagePort--5fbb540541.md) objects containing all [MessagePort](Web-API-MessagePort--5fbb540541.md) objects sent with the message, in order.

## Instance methods

_This interface also inherits methods from its parent, [Event](Web-API-Event--dafe6b375e.md)._

- [initMessageEvent()](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/initMessageEvent) *[deprecated]*
  - : Initializes a message event. **Do not use this anymore** — **use the [MessageEvent()](Web-API-MessageEvent-MessageEvent--3d211d1577.md) constructor instead.**

## Examples

In our [Basic shared worker example](https://github.com/mdn/dom-examples/tree/main/web-workers/simple-shared-worker) ([run shared worker](https://mdn.github.io/dom-examples/web-workers/simple-shared-worker/)), we have two HTML pages, each of which uses some JavaScript to perform a calculation. The different scripts are using the same worker file to perform the calculation — they can both access it, even if their pages are running inside different windows.

The following code snippet shows creation of a [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md) object using the [SharedWorker()](Web-API-SharedWorker-SharedWorker--4e7c36e918.md) constructor. Both scripts contain this:

```js
const myWorker = new SharedWorker("worker.js");
```

Both scripts then access the worker through a [MessagePort](Web-API-MessagePort--5fbb540541.md) object created using the [SharedWorker.port](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorker/port) property. If the onmessage event is attached using addEventListener, the port is manually started using its `start()` method:

```js
myWorker.port.start();
```

When the port is started, both scripts post messages to the worker and handle messages sent from it using `port.postMessage()` and `port.onmessage`, respectively:

```js
[first, second].forEach((input) => {
  input.onchange = () => {
    myWorker.port.postMessage([first.value, second.value]);
    console.log("Message posted to worker");
  };
});

myWorker.port.onmessage = (e) => {
  result1.textContent = e.data;
  console.log("Message received from worker");
};
```

Inside the worker we use the [onconnect](Web-API-SharedWorkerGlobalScope-connect_event--50f677d25b.md) handler to connect to the same port discussed above. The ports associated with that worker are accessible in the [connect](Web-API-SharedWorkerGlobalScope-connect_event--50f677d25b.md) event's `ports` property — we then use [MessagePort](Web-API-MessagePort--5fbb540541.md) `start()` method to start the port, and the `onmessage` handler to deal with messages sent from the main threads.

```js
onconnect = (e) => {
  const port = e.ports[0];

  port.addEventListener("message", (e) => {
    const workerResult = `Result: ${e.data[0] * e.data[1]}`;
    port.postMessage(workerResult);
  });

  port.start(); // Required when using addEventListener. Otherwise called implicitly by onmessage setter.
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent)

## See also

- [ExtendableMessageEvent](Web-API-ExtendableMessageEvent--eb6783cf72.md) — similar to this interface but used in interfaces that needs to give more flexibility to authors.
