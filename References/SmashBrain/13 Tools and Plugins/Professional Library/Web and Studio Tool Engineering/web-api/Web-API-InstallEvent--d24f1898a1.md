---
title: MDN — InstallEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/InstallEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 18a053610d82f98769e87e05ce153e36762e865d90cdf1c02e5f7a50472be301
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 226
---

# MDN — InstallEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md) · [ExtendableEvent: waitUntil() method](Web-API-ExtendableEvent-waitUntil--a90188e257.md) · [FetchEvent](Web-API-FetchEvent--91be10df86.md) · [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) · [InstallEvent: addRoutes() method](Web-API-InstallEvent-addRoutes--8a9dba4d50.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/InstallEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/installevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/installevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.InstallEvent`

## Reference text

The parameter passed into an [install](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/install_event) event handler function, the `InstallEvent` interface represents an install action that is dispatched on the [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) of a [ServiceWorker](Web-API-ServiceWorker--f41532192a.md). As a child of [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md), it ensures that functional events such as [FetchEvent](Web-API-FetchEvent--91be10df86.md) are not dispatched during installation.

This interface inherits from the [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md) interface.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/InstallEvent)

## Constructor

- [InstallEvent()](https://developer.mozilla.org/en-US/docs/Web/API/InstallEvent/InstallEvent)
  - : Creates a new `InstallEvent` object.

## Instance properties

_Inherits properties from its parent, [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md)_.

## Instance methods

_Inherits methods from its parent, [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md)_.

- [addRoutes()](Web-API-InstallEvent-addRoutes--8a9dba4d50.md)
  - : Specifies one or more static routes, which define rules for fetching specified resources that will be used even before service worker startup.

## Examples

This code snippet is from the [service worker prefetch sample](https://github.com/GoogleChrome/samples/blob/gh-pages/service-worker/prefetch/service-worker.js) (see [prefetch running live](https://googlechrome.github.io/samples/service-worker/prefetch/).) The code calls [ExtendableEvent.waitUntil()](Web-API-ExtendableEvent-waitUntil--a90188e257.md) in [ServiceWorkerGlobalScope.oninstall](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/install_event) and delays treating the [ServiceWorkerRegistration.installing](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/installing) worker as installed until the passed promise resolves successfully. The promise resolves when all resources have been fetched and cached, or when any exception occurs.

The code snippet also shows a best practice for versioning caches used by the service worker. Although this example has only one cache, you can use this approach for multiple caches. The code maps a shorthand identifier for a cache to a specific, versioned cache name.

> [!NOTE]
> Logging statements are visible in Google Chrome via the "Inspect" interface for the relevant service worker accessed via chrome://serviceworker-internals.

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

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/InstallEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/InstallEvent)

## See also

- [`install` event](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/install_event)
- [NotificationEvent](https://developer.mozilla.org/en-US/docs/Web/API/NotificationEvent)
- [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)
- [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md)
