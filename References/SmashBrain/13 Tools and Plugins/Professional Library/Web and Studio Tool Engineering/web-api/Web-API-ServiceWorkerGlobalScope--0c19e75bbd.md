---
title: MDN — ServiceWorkerGlobalScope
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: da38b95131ef04512f15a2c4b8639bea7b11f3286a4f1bbae6e90360e4e327ba
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 625
---

# MDN — ServiceWorkerGlobalScope

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Background Fetch API](Web-API-Background_Fetch_API--8e31b71782.md) · [Cache](Web-API-Cache--8ee2b05d75.md) · [ContentIndex](Web-API-ContentIndex--8c832299e9.md) · [CookieStore](Web-API-CookieStore--82757145a6.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkerglobalscope/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkerglobalscope/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ServiceWorkerGlobalScope`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`ServiceWorkerGlobalScope`** interface of the [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) represents the global execution context of a service worker.

Developers should keep in mind that the ServiceWorker state is not persisted across the termination/restart cycle, so each event handler should assume it's being invoked with a bare, default global state.

Once successfully registered, a service worker can and will be terminated when idle to conserve memory and processor power. An active service worker is automatically restarted to respond to events, such as [fetch](Web-API-ServiceWorkerGlobalScope-fetch_event--3c9b3886d3.md) or [message](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/message_event).

Additionally, synchronous requests are not allowed from within a service worker — only asynchronous requests, like those initiated via the [fetch()](Web-API-WorkerGlobalScope-fetch--708be0e989.md) method, can be used.

This interface inherits from the [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) interface, and its parent [EventTarget](Web-API-EventTarget--2559768534.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope)

## Instance properties

_This interface inherits properties from the [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) interface, and its parent [EventTarget](Web-API-EventTarget--2559768534.md)._

- [ServiceWorkerGlobalScope.clients](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/clients) *[read-only]*
  - : Contains the [Clients](https://developer.mozilla.org/en-US/docs/Web/API/Clients) object associated with the service worker.
- [ServiceWorkerGlobalScope.cookieStore](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/cookieStore) *[read-only]*
  - : Returns a reference to the [CookieStore](Web-API-CookieStore--82757145a6.md) object associated with the service worker.
- [ServiceWorkerGlobalScope.registration](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/registration) *[read-only]*
  - : Contains the [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) object that represents the service worker's registration.
- [ServiceWorkerGlobalScope.serviceWorker](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/serviceWorker) *[read-only]*
  - : Contains the [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) object that represents the service worker.

## Instance methods

_This interface inherits methods from the [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) interface, and its parent [EventTarget](Web-API-EventTarget--2559768534.md)._

- [ServiceWorkerGlobalScope.skipWaiting()](Web-API-ServiceWorkerGlobalScope-skipWaiting--7f0af45a32.md)
  - : Allows the current service worker registration to progress from waiting to active state while service worker clients are using it.

## Events

Listen to this event using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface.

- [activate](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/activate_event)
  - : Occurs when a [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) acquires a new [ServiceWorkerRegistration.active](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/active) worker.
- [backgroundfetchabort](Web-API-ServiceWorkerGlobalScope-backgroundfetchabort_event--e6920e6138.md) *[experimental]*
  - : Fired when a [background fetch](Web-API-Background_Fetch_API--8e31b71782.md) operation has been canceled by the user or the app.
- [backgroundfetchclick](Web-API-ServiceWorkerGlobalScope-backgroundfetchclick_event--22350d3be9.md) *[experimental]*
  - : Fired when the user has clicked on the UI for a [background fetch](Web-API-Background_Fetch_API--8e31b71782.md) operation.
- [backgroundfetchfail](Web-API-ServiceWorkerGlobalScope-backgroundfetchfail_event--c4ef119b72.md) *[experimental]*
  - : Fired when at least one of the requests in a [background fetch](Web-API-Background_Fetch_API--8e31b71782.md) operation has failed.
- [backgroundfetchsuccess](Web-API-ServiceWorkerGlobalScope-backgroundfetchsuccess_event--317e1312e4.md) *[experimental]*
  - : Fired when all of the requests in a [background fetch](Web-API-Background_Fetch_API--8e31b71782.md) operation have succeeded.
- [canmakepayment](Web-API-ServiceWorkerGlobalScope-canmakepayment_event--4773efbc37.md) *[experimental]*
  - : Fired on a payment app's service worker to check whether it is ready to handle a payment. Specifically, it is fired when the merchant website calls the [PaymentRequest()](Web-API-PaymentRequest-PaymentRequest--d11a2f1fee.md) constructor.
- [contentdelete](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/contentdelete_event) *[experimental]*
  - : Occurs when an item is removed from the [ContentIndex](Web-API-ContentIndex--8c832299e9.md).
- [cookiechange](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/cookiechange_event)
  - : Fired when a cookie change has occurred that matches the service worker's cookie change subscription list.
- [fetch](Web-API-ServiceWorkerGlobalScope-fetch_event--3c9b3886d3.md)
  - : Occurs when a [fetch()](Web-API-WorkerGlobalScope-fetch--708be0e989.md) is called.
- [install](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/install_event)
  - : Occurs when a [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) acquires a new [ServiceWorkerRegistration.installing](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/installing) worker.
- [message](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/message_event)
  - : Occurs when incoming messages are received. Controlled pages can use the [MessagePort.postMessage()](Web-API-MessagePort-postMessage--0762cebfde.md) method to send messages to service workers.
- [messageerror](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/messageerror_event)
  - : Occurs when incoming messages can't be deserialized.
- [notificationclick](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/notificationclick_event)
  - : Occurs when a user clicks on a displayed notification.
- [notificationclose](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/notificationclose_event)
  - : Occurs when a user closes a displayed notification.
- [paymentrequest](Web-API-ServiceWorkerGlobalScope-paymentrequest_event--96f17ad9b2.md) *[experimental]*
  - : Fired on a payment app when a payment flow has been initiated on the merchant website via the [PaymentRequest.show()](Web-API-PaymentRequest-show--10288ff0d5.md) method.
- [sync](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/sync_event)
  - : Triggered when a call to [SyncManager.register](https://developer.mozilla.org/en-US/docs/Web/API/SyncManager/register) is made from a service worker client page. The attempt to sync is made either immediately if the network is available or as soon as the network becomes available.
- [periodicsync](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/periodicsync_event) *[experimental]*
  - : Occurs at periodic intervals, which were specified when registering a [PeriodicSyncManager](Web-API-PeriodicSyncManager--39a504b4a1.md).
- [push](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/push_event)
  - : Occurs when a server push notification is received.
- [pushsubscriptionchange](Web-API-ServiceWorkerGlobalScope-pushsubscriptionchange_event--cc0f28837e.md)
  - : Occurs when a push subscription has been invalidated, or is about to be invalidated (e.g., when a push service sets an expiration time).

## Examples

This code snippet is from the [service worker prefetch sample](https://github.com/GoogleChrome/samples/blob/gh-pages/service-worker/prefetch/service-worker.js) (see [prefetch example live](https://googlechrome.github.io/samples/service-worker/prefetch/).) The [onfetch](Web-API-ServiceWorkerGlobalScope-fetch_event--3c9b3886d3.md) event handler listens for the `fetch` event. When fired, the code returns a promise that resolves to the first matching request in the [Cache](Web-API-Cache--8ee2b05d75.md) object. If no match is found, the code fetches a response from the network.

The code also handles exceptions thrown from the [fetch()](Web-API-WorkerGlobalScope-fetch--708be0e989.md) operation. Note that an HTTP error response (e.g., 404) will not trigger an exception. It will return a normal response object that has the appropriate error code set.

```js
self.addEventListener("fetch", (event) => {
  console.log("Handling fetch event for", event.request.url);

  event.respondWith(
    caches.match(event.request).then((response) => {
      if (response) {
        console.log("Found response in cache:", response);

        return response;
      }
      console.log("No response found in cache. About to fetch from network…");

      return fetch(event.request).then(
        (response) => {
          console.log("Response from network is:", response);

          return response;
        },
        (error) => {
          console.error("Fetching failed:", error);

          throw error;
        },
      );
    }),
  );
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope)

## See also

- [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
