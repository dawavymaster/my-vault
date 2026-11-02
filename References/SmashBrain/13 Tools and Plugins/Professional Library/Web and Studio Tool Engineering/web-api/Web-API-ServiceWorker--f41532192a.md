---
title: MDN — ServiceWorker
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 871de89aacbaf933572c770cdfc030cbf2faa4c0eab005e93098dba379b73416
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 392
---

# MDN — ServiceWorker

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [ServiceWorker: postMessage() method](Web-API-ServiceWorker-postMessage--8c096ec69d.md) · [ServiceWorker: state property](Web-API-ServiceWorker-state--0ed6ed878c.md) · [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworker/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworker/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ServiceWorker`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`ServiceWorker`** interface of the [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) provides a reference to a service worker. Multiple [browsing contexts](https://developer.mozilla.org/en-US/docs/Glossary/browsing%20context) (e.g., pages, workers, etc.) can be associated with the same service worker, each through a unique `ServiceWorker` object.

A `ServiceWorker` object is available via a number of properties:

- [ServiceWorkerRegistration.active](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/active)
- [ServiceWorkerGlobalScope.serviceWorker](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/serviceWorker)
- [ServiceWorkerContainer.controller](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/controller) — when the service worker is in `activating` or `activated` state
- [ServiceWorkerRegistration.installing](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/installing) — when the service worker is in `installing` state
- [ServiceWorkerRegistration.waiting](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/waiting) — when the service worker is in `installed` state

The [ServiceWorker.state](Web-API-ServiceWorker-state--0ed6ed878c.md) property and [`statechange` event](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker/statechange_event) can be used to check and observe changes in the lifecycle-state of the object's associated service worker.
Related lifecycle events, such as [`install`](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/install_event) and [`activate`](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/activate_event) are fired at the service worker itself.

Service workers allow static import of [ECMAScript modules](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md), if supported, using [`import`](../web-javascript/Web-JavaScript-Reference-Statements-import--c86a159b3c.md).
Dynamic import is disallowed by the specification — calling [`import()`](../web-javascript/Web-JavaScript-Reference-Operators-import--300ba3cd57.md) will throw.

Service workers can only be registered in the Window scope in some or all browsers, because the `ServiceWorker` object is not exposed to [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) and [SharedWorkerGlobalScope](Web-API-SharedWorkerGlobalScope--cc1de6fd89.md).
Check the [browser compatibility](#browser_compatibility) for information.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker)

## Instance properties

_The `ServiceWorker` interface inherits properties from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [ServiceWorker.scriptURL](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker/scriptURL) *[read-only]*
  - : Returns the `ServiceWorker` serialized script URL defined as part of [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md). The URL must be on the same origin as the document that registers the `ServiceWorker`.
- [ServiceWorker.state](Web-API-ServiceWorker-state--0ed6ed878c.md) *[read-only]*
  - : Returns the state of the service worker. It returns one of the following values: `parsed`, `installing`, `installed`, `activating`, `activated`, or `redundant`.

## Instance methods

_The `ServiceWorker` interface inherits methods from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [ServiceWorker.postMessage()](Web-API-ServiceWorker-postMessage--8c096ec69d.md)
  - : Sends a message — consisting of any [structured-cloneable](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md) JavaScript object — to the service worker. The message is transmitted to the service worker using a [message](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/message_event) event on its global scope.

## Events

- [statechange](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker/statechange_event)
  - : Fired when [ServiceWorker.state](Web-API-ServiceWorker-state--0ed6ed878c.md) changes.

- [error](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker/error_event)
  - : Fired when an error happens inside the `ServiceWorker` object.

## Examples

This code snippet is from the [service worker registration-events sample](https://github.com/GoogleChrome/samples/blob/gh-pages/service-worker/registration-events/index.html) ([live demo](https://googlechrome.github.io/samples/service-worker/registration-events/)). The code listens for any change in the [ServiceWorker.state](Web-API-ServiceWorker-state--0ed6ed878c.md) and returns its value.

```js
if ("serviceWorker" in navigator) {
  navigator.serviceWorker
    .register("service-worker.js", {
      scope: "./",
    })
    .then((registration) => {
      let serviceWorker;
      if (registration.installing) {
        serviceWorker = registration.installing;
        document.querySelector("#kind").textContent = "installing";
      } else if (registration.waiting) {
        serviceWorker = registration.waiting;
        document.querySelector("#kind").textContent = "waiting";
      } else if (registration.active) {
        serviceWorker = registration.active;
        document.querySelector("#kind").textContent = "active";
      }
      if (serviceWorker) {
        // logState(serviceWorker.state);
        serviceWorker.addEventListener("statechange", (e) => {
          // logState(e.target.state);
        });
      }
    })
    .catch((error) => {
      // Something went wrong during registration. The service-worker.js file
      // might be unavailable or contain a syntax error.
    });
} else {
  // The current browser doesn't support service workers.
  // Perhaps it is too old or we are not in a Secure Context.
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorker)

## See also

- [The Offline Cookbook](https://web.dev/articles/offline-cookbook) (service workers)
- [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [Service worker basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Using web workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)
