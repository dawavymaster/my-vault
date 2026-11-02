---
title: MDN — ExtendableEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ExtendableEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 44fcb1b449bb24e10bfd28c4c1dc79974071d875f6d26f37790bb52e7da4e836
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 405
---

# MDN — ExtendableEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [DOM events](Web-API-Document_Object_Model-Events--0f770d0111.md) · [Event](Web-API-Event--dafe6b375e.md) · [ExtendableEvent: waitUntil() method](Web-API-ExtendableEvent-waitUntil--a90188e257.md) · [FetchEvent](Web-API-FetchEvent--91be10df86.md) · [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/extendableevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/extendableevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ExtendableEvent`

## Reference text

*[worker availability: see upstream page]*

The **`ExtendableEvent`** interface extends the lifetime of the [`install`](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/install_event) and [`activate`](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/activate_event) events dispatched on the global scope as part of the service worker lifecycle. This ensures that any functional events (like [FetchEvent](Web-API-FetchEvent--91be10df86.md)) are not dispatched until it upgrades database schemas and deletes the outdated cache entries.

If [waitUntil()](Web-API-ExtendableEvent-waitUntil--a90188e257.md) is called outside of the `ExtendableEvent` handler, the browser should throw an `InvalidStateError`; note also that multiple calls will stack up, and the resulting promises will be added to the list of [extend lifetime promises](https://w3c.github.io/ServiceWorker/#extendableevent-extend-lifetime-promises).

This interface inherits from the [Event](Web-API-Event--dafe6b375e.md) interface.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableEvent)

> [!NOTE]
> This interface is only available when the global scope is a [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md). It is not available when it is a [Window](Web-API-Window--0813be973f.md), or the scope of another kind of worker.

## Constructor

- [ExtendableEvent()](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableEvent/ExtendableEvent)
  - : Creates a new `ExtendableEvent` object.

## Instance properties

_Doesn't implement any specific properties, but inherits properties from its parent, [Event](Web-API-Event--dafe6b375e.md)._

## Instance methods

_Inherits methods from its parent, [Event](Web-API-Event--dafe6b375e.md)_.

- [ExtendableEvent.waitUntil()](Web-API-ExtendableEvent-waitUntil--a90188e257.md)
  - : Extends the lifetime of the event. It is intended to be called in the [`install`](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/install_event) [event handler](Web-API-Document_Object_Model-Events--0f770d0111.md) for the [installing](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/installing) worker and on the [`activate`](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/activate_event) [event handler](Web-API-Document_Object_Model-Events--0f770d0111.md) for the [active](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/active) worker.

## Examples

This code snippet is from the [service worker prefetch sample](https://github.com/GoogleChrome/samples/blob/gh-pages/service-worker/prefetch/service-worker.js) (see [prefetch example live](https://googlechrome.github.io/samples/service-worker/prefetch/).) The code calls [ExtendableEvent.waitUntil()](Web-API-ExtendableEvent-waitUntil--a90188e257.md) in [oninstall](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/install_event), delaying treating the [ServiceWorkerRegistration.installing](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/installing) worker as installed until the passed promise resolves successfully. The promise resolves when all resources have been fetched and cached, or else when any exception occurs.

The code snippet also shows a best practice for versioning caches used by the service worker. Though there's only one cache in this example, the same approach can be used for multiple caches. It maps a shorthand identifier for a cache to a specific, versioned cache name.

> [!NOTE]
> In Chrome, logging statements are visible via the "Inspect" interface for the relevant service worker accessed via chrome://serviceworker-internals.

```js
const CACHE_VERSION = 1;
const CURRENT_CACHES = {
  prefetch: `prefetch-cache-v${CACHE_VERSION}`,
};

self.addEventListener("install", (event) => {
  const urlsToPrefetch = [
    "./static/pre_fetched.txt",
    "./static/pre_fetched.html",
    "https://www.chromium.org/_/rsrc/1302286216006/config/customLogo.gif",
  ];

  console.log(
    "Handling install event. Resources to pre-fetch:",
    urlsToPrefetch,
  );

  event.waitUntil(
    caches
      .open(CURRENT_CACHES["prefetch"])
      .then((cache) =>
        cache.addAll(
          urlsToPrefetch.map(
            (urlToPrefetch) => new Request(urlToPrefetch, { mode: "no-cors" }),
          ),
        ),
      )
      .then(() => {
        console.log("All resources have been fetched and cached.");
      })
      .catch((error) => {
        console.error("Pre-fetching failed:", error);
      }),
  );
});
```

> [!NOTE]
> When fetching resources, it's very important to use `{mode: 'no-cors'}` if there is any chance that the resources are served off of a server that doesn't support [CORS](../glossary/Glossary-CORS--da176def7b.md). In this example, [www.chromium.org](https://www.chromium.org/) doesn't support CORS.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableEvent)

## See also

- [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Using web workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)
