---
title: MDN — ServiceWorkerRegistration
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b325265d7ccd8fe81713c1ca3ad6bf87881f56648b8f10934c903d5975594611
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 517
---

# MDN — ServiceWorkerRegistration

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ContentIndex](Web-API-ContentIndex--8c832299e9.md) · [CookieStoreManager](Web-API-CookieStoreManager--71f76c2ae1.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [NavigationPreloadManager](Web-API-NavigationPreloadManager--4ffc939b95.md) · [PeriodicSyncManager](Web-API-PeriodicSyncManager--39a504b4a1.md) · [PushManager](Web-API-PushManager--b7a9e4b213.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkerregistration/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkerregistration/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ServiceWorkerRegistration`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`ServiceWorkerRegistration`** interface of the [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) represents the service worker registration. You register a service worker to control one or more pages that share the same origin.

The lifetime of a service worker registration is beyond that of the `ServiceWorkerRegistration` objects that represent them within the lifetime of their corresponding service worker clients. The browser maintains a persistent list of active `ServiceWorkerRegistration` objects.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration)

## Instance properties

_Also inherits properties from its parent interface,_ [EventTarget](Web-API-EventTarget--2559768534.md).

- [ServiceWorkerRegistration.active](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/active) *[read-only]*
  - : Returns a service worker whose state is `activating` or `activated`. This is initially set to `null`. An active worker will control a [Client](https://developer.mozilla.org/en-US/docs/Web/API/Client) if the client's URL falls within the scope of the registration (the `scope` option set when [ServiceWorkerContainer.register](Web-API-ServiceWorkerContainer-register--621eccdc62.md) is first called.)
- [ServiceWorkerRegistration.backgroundFetch](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/backgroundFetch) *[read-only]* *[experimental]*
  - : Returns a reference to a [BackgroundFetchManager](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchManager) object, which manages background fetch operations.
- [ServiceWorkerRegistration.cookies](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/cookies) *[read-only]*
  - : Returns a reference to the [CookieStoreManager](Web-API-CookieStoreManager--71f76c2ae1.md) interface, which allows subscribe and unsubscribe to cookie change events.
- [ServiceWorkerRegistration.index](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/index) *[read-only]* *[experimental]*
  - : Returns a reference to the [ContentIndex](Web-API-ContentIndex--8c832299e9.md) interface, for managing indexed content for offline viewing.
- [ServiceWorkerRegistration.installing](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/installing) *[read-only]*
  - : Returns a service worker whose state is `installing`. This is initially set to `null`.
- [ServiceWorkerRegistration.navigationPreload](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/navigationPreload) *[read-only]*
  - : Returns the instance of [NavigationPreloadManager](Web-API-NavigationPreloadManager--4ffc939b95.md) associated with the current service worker registration.
- [ServiceWorkerRegistration.paymentManager](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/paymentManager) *[read-only]* *[experimental]*
  - : Returns a payment app's [PaymentManager](https://developer.mozilla.org/en-US/docs/Web/API/PaymentManager) instance, which is used to manage various payment app functionality.
- [ServiceWorkerRegistration.periodicSync](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/periodicSync) *[read-only]* *[experimental]*
  - : Returns a reference to the [PeriodicSyncManager](Web-API-PeriodicSyncManager--39a504b4a1.md) interface, which allows for registering of tasks to run at specific intervals.
- [ServiceWorkerRegistration.pushManager](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/pushManager) *[read-only]*
  - : Returns a reference to the [PushManager](Web-API-PushManager--b7a9e4b213.md) interface for managing push subscriptions including subscribing, getting an active subscription, and accessing push permission status.
- [ServiceWorkerRegistration.scope](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/scope) *[read-only]*
  - : Returns a string representing a URL that defines a service worker's registration scope; that is, the range of URLs the service worker can control.
- [ServiceWorkerRegistration.sync](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/sync) *[read-only]*
  - : Returns a reference to the [SyncManager](https://developer.mozilla.org/en-US/docs/Web/API/SyncManager) interface, which manages background synchronization processes.
- [ServiceWorkerRegistration.updateViaCache](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/updateViaCache) *[read-only]*
  - : Returns the value of the setting used to determine the circumstances in which the browser will consult the HTTP cache when it tries to update the service worker or any scripts that are imported via [importScripts()](Web-API-WorkerGlobalScope-importScripts--a3babe0af0.md). It can be one of the following: `imports`, `all`, or `none`.
- [ServiceWorkerRegistration.waiting](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/waiting) *[read-only]*
  - : Returns a service worker whose state is `installed`. This is initially set to `null`.

## Instance methods

_Also inherits methods from its parent interface,_ [EventTarget](Web-API-EventTarget--2559768534.md).

- [ServiceWorkerRegistration.getNotifications()](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/getNotifications)
  - : Returns a list of the notifications in the order that they were created from the current origin via the current service worker registration.
- [ServiceWorkerRegistration.showNotification()](Web-API-ServiceWorkerRegistration-showNotification--c5f2a48993.md)
  - : Displays the notification with the requested title.
- [ServiceWorkerRegistration.unregister()](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/unregister)
  - : Unregisters the service worker registration and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md). The service worker will finish any ongoing operations before it is unregistered.
- [ServiceWorkerRegistration.update()](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/update)
  - : Checks the server for an updated version of the service worker without consulting caches.

## Events

- [updatefound](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/updatefound_event)
  - : Fired any time the [ServiceWorkerRegistration.installing](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/installing) property acquires a new service worker.

## Examples

In this example, the code first checks whether the browser supports service workers and if so registers one. Next, it adds an `updatefound` listener in which it uses the service worker registration to listen for further changes to the service worker's state. If the service worker hasn't changed since the last time it was registered, then the `updatefound` event will not be fired.

```js
if ("serviceWorker" in navigator) {
  navigator.serviceWorker
    .register("/sw.js")
    .then((registration) => {
      registration.addEventListener("updatefound", () => {
        // If updatefound is fired, it means that there's
        // a new service worker being installed.
        const installingWorker = registration.installing;
        console.log(
          "A new service worker is being installed:",
          installingWorker,
        );

        // You can listen for changes to the installing service worker's
        // state via installingWorker.onstatechange
      });
    })
    .catch((error) => {
      console.error(`Service worker registration failed: ${error}`);
    });
} else {
  console.error("Service workers are not supported.");
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration)

## See also

- [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Using web workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)
