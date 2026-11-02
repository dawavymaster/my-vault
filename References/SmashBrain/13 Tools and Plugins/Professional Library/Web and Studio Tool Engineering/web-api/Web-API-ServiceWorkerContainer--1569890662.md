---
title: MDN — ServiceWorkerContainer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c57d32635fb8b156654a4fcca2337ace859e36002262694b34481b0a0d983400
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 375
---

# MDN — ServiceWorkerContainer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client: postMessage() method](Web-API-Client-postMessage--35ddb7bbbd.md) · [MessagePort: postMessage() method](Web-API-MessagePort-postMessage--0762cebfde.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) · [ServiceWorkerContainer: register() method](Web-API-ServiceWorkerContainer-register--621eccdc62.md) · [ServiceWorkerContainer: startMessages() method](Web-API-ServiceWorkerContainer-startMessages--56f1523005.md) · [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkercontainer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkercontainer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ServiceWorkerContainer`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`ServiceWorkerContainer`** interface of the [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) provides an object representing the service worker as an overall unit in the network ecosystem, including facilities to register, unregister and update service workers, and access the state of service workers and their registrations.

Most importantly, it exposes the [ServiceWorkerContainer.register()](Web-API-ServiceWorkerContainer-register--621eccdc62.md) method used to register service workers, and the [ServiceWorkerContainer.controller](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/controller) property used to determine whether or not the current page is actively controlled.

`ServiceWorkerContainer` objects are exposed in the Window scope through [Navigator.serviceWorker](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/serviceWorker) and in workers using [WorkerNavigator.serviceWorker](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/serviceWorker) (if supported — check [browser compatibility](#browser_compatibility)).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer)

## Instance properties

- [ServiceWorkerContainer.controller](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/controller) *[read-only]*
  - : A [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) object that represents the active service worker controlling the current page or `null` if the page has no active or activating service worker.
- [ServiceWorkerContainer.ready](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/ready) *[read-only]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with the [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) associated with the current page, but only when there is an active service worker.
    This provides a mechanism to defer code execution until a service worker is active.

## Instance methods

- [ServiceWorkerContainer.getRegistration()](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/getRegistration)
  - : Gets a [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) object whose scope matches the provided document URL. The method returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to a [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) or `undefined`.
- [ServiceWorkerContainer.getRegistrations()](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/getRegistrations)
  - : Returns all [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) objects associated with a `ServiceWorkerContainer` in an array. The method returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to an array of [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md).
- [ServiceWorkerContainer.register()](Web-API-ServiceWorkerContainer-register--621eccdc62.md)
  - : Creates or updates a [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) for the given `scriptURL`.
- [ServiceWorkerContainer.startMessages()](Web-API-ServiceWorkerContainer-startMessages--56f1523005.md)
  - : Explicitly starts the flow of messages being dispatched from a service worker to pages under its control (e.g., sent via [Client.postMessage()](Web-API-Client-postMessage--35ddb7bbbd.md)). This can be used to react to sent messages earlier, even before that page's content has finished loading.

## Events

- [controllerchange](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/controllerchange_event)
  - : Fired when the document's associated [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) acquires a new [active](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/active) worker.
- [message](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/message_event)
  - : Fired when incoming messages are received by the `ServiceWorkerContainer` object (e.g., via a [MessagePort.postMessage()](Web-API-MessagePort-postMessage--0762cebfde.md) call).
- [messageerror](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/messageerror_event)
  - : Fired when incoming messages cannot be deserialized by the `ServiceWorkerContainer` object (e.g., via a [MessagePort.postMessage()](Web-API-MessagePort-postMessage--0762cebfde.md) call).

## Examples

The example below first checks to see if the browser supports service workers. If supported, the code registers the service worker and determines if the page is actively controlled by the service worker. If it isn't, it prompts the user to reload the page so the service worker can take control. The code also reports any registration failures.

```js
if ("serviceWorker" in navigator) {
  // Register a service worker hosted at the root of the
  // site using the default scope.
  navigator.serviceWorker
    .register("/sw.js")
    .then((registration) => {
      console.log("Service worker registration succeeded:", registration);

      // At this point, you can optionally do something
      // with registration. See https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration
    })
    .catch((error) => {
      console.error(`Service worker registration failed: ${error}`);
    });

  // Independent of the registration, let's also display
  // information about whether the current page is controlled
  // by an existing service worker, and when that
  // controller changes.

  // First, do a one-off check if there's currently a
  // service worker in control.
  if (navigator.serviceWorker.controller) {
    console.log(
      "This page is currently controlled by:",
      navigator.serviceWorker.controller,
    );
  }

  // Then, register a handler to detect when a new or
  // updated service worker takes control.
  navigator.serviceWorker.oncontrollerchange = () => {
    console.log(
      "This page is now controlled by",
      navigator.serviceWorker.controller,
    );
  };
} else {
  console.log("Service workers are not supported.");
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer)

## See also

- [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Using web workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)
