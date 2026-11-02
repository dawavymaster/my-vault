---
title: MDN — ExtendableMessageEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ExtendableMessageEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 782f3dccff1c16c04b8abfd4b45319e11a7d4597d2def60e540121f6d47ab3b7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 208
---

# MDN — ExtendableMessageEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Channel Messaging API](Web-API-Channel_Messaging_API--46f7d13a68.md) · [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md) · [ExtendableMessageEvent: ExtendableMessageEvent() constructor](Web-API-ExtendableMessageEvent-ExtendableMessageEvent--5eb790204e.md) · [MessagePort](Web-API-MessagePort--5fbb540541.md) · [Using server-sent events](Web-API-Server-sent_events-Using_server-sent_events--3e841a1f37.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableMessageEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/extendablemessageevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/extendablemessageevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ExtendableMessageEvent`

## Reference text

*[worker availability: see upstream page]*

The **`ExtendableMessageEvent`** interface of the [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) represents the event object of a [message](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/message_event) event fired on a service worker (when a message is received on the [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) from another context) — extends the lifetime of such events.

This interface inherits from the [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md) interface.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableMessageEvent)

## Constructor

- [ExtendableMessageEvent()](Web-API-ExtendableMessageEvent-ExtendableMessageEvent--5eb790204e.md)
  - : Creates a new `ExtendableMessageEvent` object instance.

## Instance properties

_Inherits properties from its parent, [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md)_.

- [ExtendableMessageEvent.data](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableMessageEvent/data) *[read-only]*
  - : Returns the event's data. It can be any data type. If dispatched in `messageerror` event, the property will be `null`.
- [ExtendableMessageEvent.origin](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableMessageEvent/origin) *[read-only]*
  - : Returns the origin of the [Client](https://developer.mozilla.org/en-US/docs/Web/API/Client) that sent the message.
- [ExtendableMessageEvent.lastEventId](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableMessageEvent/lastEventId) *[read-only]*
  - : Represents, in [server-sent events](Web-API-Server-sent_events-Using_server-sent_events--3e841a1f37.md), the last event ID of the event source.
- [ExtendableMessageEvent.source](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableMessageEvent/source) *[read-only]*
  - : Returns a reference to the [Client](https://developer.mozilla.org/en-US/docs/Web/API/Client) object that sent the message.
- [ExtendableMessageEvent.ports](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableMessageEvent/ports) *[read-only]*
  - : Returns the array containing the [MessagePort](Web-API-MessagePort--5fbb540541.md) objects representing the ports of the associated message channel.

## Instance methods

_Inherits methods from its parent, [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md)_.

## Examples

In the below example a page gets a handle to the [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) object via [ServiceWorkerRegistration.active](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/active), and then calls its `postMessage()` function.

```js
// in the page being controlled
if (navigator.serviceWorker) {
  navigator.serviceWorker.register("service-worker.js");

  navigator.serviceWorker.addEventListener("message", (event) => {
    // event is a MessageEvent object
    console.log(`The service worker sent me a message: ${event.data}`);
  });

  navigator.serviceWorker.ready.then((registration) => {
    registration.active.postMessage("Hi service worker");
  });
}
```

The service worker can receive the message by listening to the `message` event:

```js
// in the service worker
addEventListener("message", (event) => {
  // event is an ExtendableMessageEvent object
  console.log(`The client sent me a message: ${event.data}`);

  event.source.postMessage("Hi client");
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableMessageEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableMessageEvent)

## See also

- [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Channel Messaging](Web-API-Channel_Messaging_API--46f7d13a68.md)
