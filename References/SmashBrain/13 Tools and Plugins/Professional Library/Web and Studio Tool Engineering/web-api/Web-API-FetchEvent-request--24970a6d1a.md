---
title: 'MDN — FetchEvent: request property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/request
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 607eb0cd8628c41402a770c7ea09ac3114ecbabe5443a76d77095b0d3b6e3b67
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 178
---

# MDN — FetchEvent: request property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cache](Web-API-Cache--8ee2b05d75.md) · [FetchEvent](Web-API-FetchEvent--91be10df86.md) · [FetchEvent: FetchEvent() constructor](Web-API-FetchEvent-FetchEvent--8dc4a3008b.md) · [FetchEvent: respondWith() method](Web-API-FetchEvent-respondWith--2b40a27dff.md) · [Request](Web-API-Request--770242b0f7.md) · [ServiceWorkerGlobalScope: fetch event](Web-API-ServiceWorkerGlobalScope-fetch_event--3c9b3886d3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/request) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fetchevent/request/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fetchevent/request/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.FetchEvent.request`

## Reference text

*[worker availability: see upstream page]*

The **`request`** read-only property of the
[FetchEvent](Web-API-FetchEvent--91be10df86.md) interface returns the [Request](Web-API-Request--770242b0f7.md) that triggered
the event handler.

This property is non-nullable (since version 46, in the case of Firefox.) If a request
is not provided by some other means, the constructor `options` object must
contain a request (see [FetchEvent()](Web-API-FetchEvent-FetchEvent--8dc4a3008b.md).)

## Value

A [Request](Web-API-Request--770242b0f7.md) object.

## Examples

This code snippet is from the [service worker fetch sample](https://github.com/GoogleChrome/samples/blob/gh-pages/service-worker/prefetch/service-worker.js) ([run the fetch sample live](https://googlechrome.github.io/samples/service-worker/prefetch/)). The [onfetch](Web-API-ServiceWorkerGlobalScope-fetch_event--3c9b3886d3.md) event handler
listens for the `fetch` event. When fired, pass a promise that back to the
controlled page to [FetchEvent.respondWith()](Web-API-FetchEvent-respondWith--2b40a27dff.md).
This promise resolves to the first matching URL request in the [Cache](Web-API-Cache--8ee2b05d75.md)
object. If no match is found, the code fetches a response from the network.

The code also handles exceptions thrown from the
[fetch()](Web-API-Window-fetch--920006feb5.md) operation. Note that an HTTP error
response (e.g., 404) will not trigger an exception. It will return a normal response
object that has the appropriate error code set.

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

      return fetch(event.request)
        .then((response) => {
          console.log("Response from network is:", response);

          return response;
        })
        .catch((error) => {
          console.error("Fetching failed:", error);

          throw error;
        });
    }),
  );
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/request)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/request)

## See also

- [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Using web workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)
