---
title: 'MDN — Client: postMessage() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Client/postMessage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 63dbe30ff7627d56ed2fef4e698b794859fc347d9948d8382f9fb83011f87b6e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 237
---

# MDN — Client: postMessage() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MessagePort](Web-API-MessagePort--5fbb540541.md) · [ServiceWorkerContainer](Web-API-ServiceWorkerContainer--1569890662.md) · [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md) · [The structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md) · [Transferable objects](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Client/postMessage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/client/postmessage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/client/postmessage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Client.postMessage`

## Reference text

*[worker availability: see upstream page]*

The **`postMessage()`** method of the
[Client](https://developer.mozilla.org/en-US/docs/Web/API/Client) interface allows a service worker to send a message to a client
(a [Window](Web-API-Window--0813be973f.md), [Worker](Web-API-Worker--631c914a06.md), or [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md)). The
message is received in the `message` event on
[navigator.serviceWorker](Web-API-ServiceWorkerContainer--1569890662.md).

## Syntax

```js-nolint
postMessage(message)
postMessage(message, transfer)
postMessage(message, options)
```

### Parameters

- `message`
  - : The message to send to the client. This can be any [structured-cloneable type](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md).

    > [!NOTE]
    > A service worker is not in the same [agent cluster](../web-javascript/Web-JavaScript-Reference-Execution_model--63ab8b6c73.md) as its client, and therefore cannot share memory. [SharedArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md) objects, or buffer views backed by one, cannot be posted across agent clusters. Trying to do so will generate a [messageerror](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel/messageerror_event) event containing a `DataCloneError` [DOMException](Web-API-DOMException--e2b088cb9e.md) on the receiving end.

- `transfer` *[optional]*
  - : An optional [array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of [transferable objects](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) to transfer ownership of. The ownership of these objects is given to the destination side and they are no longer usable on the sending side. These transferable objects are not automatically sent; they must either be contained in the message or be accessible to the recipient via other means, such as [MessagePort](Web-API-MessagePort--5fbb540541.md) via [MessageEvent.ports](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/ports).
- `options` *[optional]*
  - : An optional object containing the following properties:
    - `transfer` *[optional]*
      - : Has the same meaning as the `transfer` parameter.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

The code below sends a message from a service worker to a client. The client is fetched using the [get()](https://developer.mozilla.org/en-US/docs/Web/API/Clients/get) method on [clients](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/clients), which is a global in service worker scope.

```js
addEventListener("fetch", (event) => {
  event.waitUntil(
    (async () => {
      // Exit early if we don't have access to the client.
      // Eg, if it's cross-origin.
      if (!event.clientId) return;

      // Get the client.
      const client = await self.clients.get(event.clientId);
      // Exit early if we don't get the client.
      // Eg, if it closed.
      if (!client) return;

      // Send a message to the client.
      client.postMessage({
        msg: "Hey I just got a fetch from you!",
        url: event.request.url,
      });
    })(),
  );
});
```

Receiving that message:

```js
navigator.serviceWorker.addEventListener("message", (event) => {
  console.log(event.data.msg, event.data.url);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Client/postMessage)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Client/postMessage)
