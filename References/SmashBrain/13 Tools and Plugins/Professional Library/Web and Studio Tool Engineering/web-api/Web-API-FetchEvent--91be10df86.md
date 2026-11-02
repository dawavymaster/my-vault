---
title: MDN — FetchEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7cd605f0ce3f0e3d49036ed0340b71540980079898417268be8947e8d1afb809
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 277
---

# MDN — FetchEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md) · [ExtendableEvent: waitUntil() method](Web-API-ExtendableEvent-waitUntil--a90188e257.md) · [FetchEvent: FetchEvent() constructor](Web-API-FetchEvent-FetchEvent--8dc4a3008b.md) · [FetchEvent: preloadResponse property](Web-API-FetchEvent-preloadResponse--8c151cce4f.md) · [FetchEvent: request property](Web-API-FetchEvent-request--24970a6d1a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fetchevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fetchevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.FetchEvent`

## Reference text

*[worker availability: see upstream page]*

This is the event type for `fetch` events dispatched on the [service worker global scope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md). It contains information about the fetch, including the request and how the receiver will treat the response. It provides the [event.respondWith()](Web-API-FetchEvent-respondWith--2b40a27dff.md) method, which allows us to provide a response to this fetch.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent)

## Constructor

- [FetchEvent()](Web-API-FetchEvent-FetchEvent--8dc4a3008b.md)
  - : Creates a new `FetchEvent` object. This constructor is not typically used. The browser creates these objects and provides them to `fetch` event callbacks.

## Instance properties

_Inherits properties from its ancestor, [Event](Web-API-Event--dafe6b375e.md)_.

- [FetchEvent.clientId](https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/clientId) *[read-only]*
  - : The [id](https://developer.mozilla.org/en-US/docs/Web/API/Client/id) of the same-origin [client](https://developer.mozilla.org/en-US/docs/Web/API/Client) that initiated the fetch.
- [FetchEvent.handled](https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/handled) *[read-only]*
  - : A promise that is pending while the event has not been handled, and fulfilled once it has.
- [FetchEvent.isReload](https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/isReload) *[read-only]* *[deprecated]* [Upstream template: Non-standard_inline]
  - : Returns `true` if the event was dispatched by the user attempting to reload the page, and `false` otherwise.
- [FetchEvent.preloadResponse](Web-API-FetchEvent-preloadResponse--8c151cce4f.md) *[read-only]*
  - : A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) for a [Response](Web-API-Response--3be930f95e.md), or `undefined` if this fetch is not a navigation, or [navigation preload](Web-API-NavigationPreloadManager--4ffc939b95.md) is not enabled.
- [FetchEvent.resultingClientId](https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/resultingClientId) *[read-only]*
  - : The [id](https://developer.mozilla.org/en-US/docs/Web/API/Client/id) of the [client](https://developer.mozilla.org/en-US/docs/Web/API/Client) that replaces the previous client during a page navigation.
- [FetchEvent.request](Web-API-FetchEvent-request--24970a6d1a.md) *[read-only]*
  - : The [Request](Web-API-Request--770242b0f7.md) the browser intends to make.

## Instance methods

_Inherits methods from its parent, [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md)_.

- [FetchEvent.respondWith()](Web-API-FetchEvent-respondWith--2b40a27dff.md)
  - : Prevent the browser's default fetch handling, and provide (a promise for) a response yourself.
- [ExtendableEvent.waitUntil()](Web-API-ExtendableEvent-waitUntil--a90188e257.md)
  - : Extends the lifetime of the event. Used to notify the browser of tasks that extend beyond the returning of a response, such as streaming and caching.

## Examples

This fetch event uses the browser default for non-GET requests.
For GET requests it tries to return a match in the cache, and falls back to the network. If it finds a match in the cache, it asynchronously updates the cache for next time.

```js
self.addEventListener("fetch", (event) => {
  // Let the browser do its default thing
  // for non-GET requests.
  if (event.request.method !== "GET") return;

  // Prevent the default, and handle the request ourselves.
  event.respondWith(
    (async () => {
      // Try to get the response from a cache.
      const cache = await caches.open("dynamic-v1");
      const cachedResponse = await cache.match(event.request);

      if (cachedResponse) {
        // If we found a match in the cache, return it, but also
        // update the entry in the cache in the background.
        event.waitUntil(cache.add(event.request));
        return cachedResponse;
      }

      // If we didn't find a match in the cache, use the network.
      return fetch(event.request);
    })(),
  );
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent)

## See also

- [`fetch` event](Web-API-ServiceWorkerGlobalScope-fetch_event--3c9b3886d3.md)
- [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)
- [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md)
