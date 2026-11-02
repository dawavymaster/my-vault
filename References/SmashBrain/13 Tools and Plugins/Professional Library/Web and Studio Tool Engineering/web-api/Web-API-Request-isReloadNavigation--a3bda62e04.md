---
title: 'MDN — Request: isReloadNavigation property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Request/isReloadNavigation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e489e9ed3240ca538f5f7aad9e5ca22eaf6f916937fef9730bc89905b251091b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 216
upstream_status:
- experimental
---

# MDN — Request: isReloadNavigation property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cache](Web-API-Cache--8ee2b05d75.md) · [History: go() method](Web-API-History-go--8aaeee6304.md) · [Navigation: reload() method](Web-API-Navigation-reload--e9b8402e68.md) · [Request](Web-API-Request--770242b0f7.md) · [Request: mode property](Web-API-Request-mode--ccf8750b05.md) · [ServiceWorkerGlobalScope: fetch event](Web-API-ServiceWorkerGlobalScope-fetch_event--3c9b3886d3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Request/isReloadNavigation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/request/isreloadnavigation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/request/isreloadnavigation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Request.isReloadNavigation`

## Reference text

*[worker availability: see upstream page]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Request/isReloadNavigation)

The **`isReloadNavigation`** read-only property of the [Request](Web-API-Request--770242b0f7.md) interface is a boolean indicating whether the request is a user-triggered reload.

A user-triggered reload can be triggered via a browser control, such as pressing <kbd>Cmd</kbd>/<kbd>Ctrl</kbd> + <kbd>R</kbd> or clicking the browser's reload button, or programmatically (for example, by calling [Location.reload()](https://developer.mozilla.org/en-US/docs/Web/API/Location/reload), [History.go(0)](Web-API-History-go--8aaeee6304.md), or [Navigation.reload()](Web-API-Navigation-reload--e9b8402e68.md)).

This property is primarily used within service worker [fetch](Web-API-ServiceWorkerGlobalScope-fetch_event--3c9b3886d3.md) event handlers to respond appropriately to reload requests versus non-reload requests.
For example, a reload request indicates that the user expects current data, so it should prefer content from the server over that from a cache.

## Value

A boolean value.

## Examples

### Basic usage

The following example can be used inside a service worker script to check for reloads and respond appropriately.

Inside a [fetch](Web-API-ServiceWorkerGlobalScope-fetch_event--3c9b3886d3.md) event handler, we first check whether the event's [Request.mode](Web-API-Request-mode--ccf8750b05.md) is `navigate` and `isReloadNavigation` properties are `true`. If so, this is a reload navigation; we therefore fetch the page from the network to provide an updated version. If that fails, we try retrieving the page from the [Cache](Web-API-Cache--8ee2b05d75.md) as a fallback.

If the navigation is not a reload navigation, we try retrieving the page from the `Cache` first, and only fetch from the network if a cached version of the page is not found.

```js
self.addEventListener("fetch", (event) => {
  if (event.request.mode === "navigate" && event.request.isReloadNavigation) {
    event.respondWith(
      fetch(event.request).catch(() => caches.match(event.request)),
    );
  } else {
    event.respondWith(
      caches
        .match(event.request)
        .then((cached) => cached || fetch(event.request)),
    );
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Request/isReloadNavigation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Request/isReloadNavigation)

## See also

- [Navigation API](https://developer.mozilla.org/en-US/docs/Web/API/Navigation%20API)
