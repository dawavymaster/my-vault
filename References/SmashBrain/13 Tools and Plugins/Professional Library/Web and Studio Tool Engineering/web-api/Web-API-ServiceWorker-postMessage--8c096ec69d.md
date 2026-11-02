---
title: 'MDN — ServiceWorker: postMessage() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker/postMessage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c7a07cf439211f5cfb51a7b212cc615a09d945aa64552859bcaa5e4fb27e771b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 396
---

# MDN — ServiceWorker: postMessage() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client: postMessage() method](Web-API-Client-postMessage--35ddb7bbbd.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MessagePort](Web-API-MessagePort--5fbb540541.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) · [ServiceWorkerContainer](Web-API-ServiceWorkerContainer--1569890662.md) · [The structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker/postMessage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworker/postmessage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworker/postmessage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ServiceWorker.postMessage`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`postMessage()`** method of the [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) interface sends a message to the worker. The first parameter is the data to send to the worker. The data may be any JavaScript object which can be handled by the [structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md).

The service worker can send back information to its clients by using the [postMessage()](Web-API-Client-postMessage--35ddb7bbbd.md) method. The message will not be sent back to this `ServiceWorker` object but to the associated [ServiceWorkerContainer](Web-API-ServiceWorkerContainer--1569890662.md) available via [navigator.serviceWorker](https://developer.mozilla.org/en-US/docs/Web/API/navigator/serviceWorker).

## Syntax

```js-nolint
postMessage(message)
postMessage(message, transfer)
postMessage(message, options)
```

### Parameters

- `message`
  - : The object to deliver to the worker; this will be in the `data` field in the event delivered to the [message](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/message_event) event. This may be any JavaScript object handled by the [structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md).

    The `message` parameter is mandatory. If the data to be passed to the worker is unimportant, `null` or `undefined` must be passed explicitly.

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

### Exceptions

- [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)
  - : Thrown if the `message` parameter is not provided.

## Examples

In this example a [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) is created and a message is immediately sent:

```js
navigator.serviceWorker.register("service-worker.js");

navigator.serviceWorker.ready.then((registration) => {
  registration.active.postMessage(
    "Test message sent immediately after creation",
  );
});
```

In order to receive the message, the service worker, in `service-worker.js` has to listen to the [message](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/message_event) event on its global scope.

```js
// This must be in `service-worker.js`
addEventListener("message", (event) => {
  console.log(`Message received: ${event.data}`);
});
```

Note that the service worker can send back messages to the main thread using the [postMessage()](Web-API-Client-postMessage--35ddb7bbbd.md) method. To receive it, the main thread needs to listen for a [message](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/message_event) event on the [ServiceWorkerContainer](Web-API-ServiceWorkerContainer--1569890662.md) object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker/postMessage)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker/postMessage)

## See also

- The [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) interface it belongs to.
- Its counterpart, the [postMessage()](Web-API-Client-postMessage--35ddb7bbbd.md) method that a service worker must use to send a message back to the associated [ServiceWorkerContainer](Web-API-ServiceWorkerContainer--1569890662.md).
