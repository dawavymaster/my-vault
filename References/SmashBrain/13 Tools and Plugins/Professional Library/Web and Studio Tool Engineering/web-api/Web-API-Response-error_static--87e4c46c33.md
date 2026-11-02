---
title: 'MDN — Response: error() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Response/error_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 246c5a166930e966895e4dcab8dbb3d4804de4d39355c2721832448220349060
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 168
---

# MDN — Response: error() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Response](Web-API-Response--3be930f95e.md) · [Response: type property](Web-API-Response-type--e2e4755add.md) · [ServiceWorkerGlobalScope: fetch event](Web-API-ServiceWorkerGlobalScope-fetch_event--3c9b3886d3.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) · [Window: fetch() method](Web-API-Window-fetch--920006feb5.md) · [HTTP: Hypertext Transfer Protocol](../web-http/Web-HTTP--b32a60486b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Response/error_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/error_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/error_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.Response.error_static`

## Reference text

*[worker availability: see upstream page]*

The **`error()`** static method of the [Response](Web-API-Response--3be930f95e.md) interface returns a new `Response` object associated with a network error.

This is mainly useful when writing service workers: it enables a service worker to send a response from a [fetch](Web-API-ServiceWorkerGlobalScope-fetch_event--3c9b3886d3.md) event handler that will cause the [fetch()](Web-API-Window-fetch--920006feb5.md) call in the main app code to reject the promise.

An error response has its [type](Web-API-Response-type--e2e4755add.md) set to `error`.

## Syntax

```js-nolint
Response.error()
```

### Parameters

None.

### Return value

A [Response](Web-API-Response--3be930f95e.md) object.

## Examples

### Returning a network error from a service worker

Suppose a web app has a service worker, which contains the following `fetch` event handler:

```js
// service-worker.js

self.addEventListener("fetch", (event) => {
  const url = new URL(event.request.url);
  if (url.pathname === "/salamander.jpg") {
    event.respondWith(Response.error());
  }
});
```

With this service worker, all fetch requests from the app will pass through the service worker to the network, except for requests to fetch "salamander.jpg", which will reject. This means that the following main thread code would throw an error, and the `catch` handler will run.

```js
// main.js

const image = document.querySelector("#image");

try {
  const response = await fetch("salamander.jpg");
  const blob = await response.blob();
  const objectURL = URL.createObjectURL(blob);
  image.src = objectURL;
} catch (e) {
  console.error(e);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/error_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/error_static)

## See also

- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
