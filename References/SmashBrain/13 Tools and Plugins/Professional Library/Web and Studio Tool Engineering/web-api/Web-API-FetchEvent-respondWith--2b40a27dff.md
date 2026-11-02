---
title: 'MDN — FetchEvent: respondWith() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/respondWith
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5283d5f5fd91fef3f1b7aca9c7c1c5f60f2c4d2d72c6e17ee9e3b338f64b5579
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 483
---

# MDN — FetchEvent: respondWith() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cache: match() method](Web-API-Cache-match--2b3b1d5b98.md) · [CacheStorage: keys() method](Web-API-CacheStorage-keys--d2ed1ba7fd.md) · [CacheStorage: match() method](Web-API-CacheStorage-match--bc51398c12.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [FetchEvent](Web-API-FetchEvent--91be10df86.md) · [FetchEvent: request property](Web-API-FetchEvent-request--24970a6d1a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/respondWith) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fetchevent/respondwith/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fetchevent/respondwith/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.FetchEvent.respondWith`

## Reference text

*[worker availability: see upstream page]*

The **`respondWith()`** method of
[FetchEvent](Web-API-FetchEvent--91be10df86.md) prevents the browser's default fetch handling, and
allows you to provide a promise for a [Response](Web-API-Response--3be930f95e.md) yourself.

In most cases you can provide any response that the receiver understands. For example,
if an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) initiates the request, the response body needs to be
image data. For security reasons, there are a few global rules:

- You can only return [Response](Web-API-Response--3be930f95e.md) objects of [type](Web-API-Response-type--e2e4755add.md)
  `"opaque"` if the [fetchEvent.request](Web-API-FetchEvent-request--24970a6d1a.md) object's
  [mode](Web-API-Request-mode--ccf8750b05.md) is `"no-cors"`. This prevents the
  leaking of private data.
- You can only return [Response](Web-API-Response--3be930f95e.md) objects of [type](Web-API-Response-type--e2e4755add.md)
  `"opaqueredirect"` if the [fetchEvent.request](Web-API-FetchEvent-request--24970a6d1a.md)
  object's [mode](Web-API-Request-mode--ccf8750b05.md) is `"manual"`.
- You cannot return [Response](Web-API-Response--3be930f95e.md) objects of [type](Web-API-Response-type--e2e4755add.md)
  `"cors"` if the [fetchEvent.request](Web-API-FetchEvent-request--24970a6d1a.md) object's
  [mode](Web-API-Request-mode--ccf8750b05.md) is `"same-origin"`.

## Syntax

```js-nolint
respondWith(response)
```

### Parameters

- `response`
  - : A [Response](Web-API-Response--3be930f95e.md) or a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to a
    `Response`. Otherwise, a network error is returned to Fetch.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `NetworkError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if a network error is triggered on certain combinations of
    [FetchEvent.request.mode](Web-API-Request-mode--ccf8750b05.md) and
    [Response.type](Web-API-Response-type--e2e4755add.md) values, as hinted at in the "global rules"
    listed above.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if the event has not been dispatched or `respondWith()` has
    already been invoked.

## Description

### Specifying the final URL of a resource

From Firefox 59 onwards, when a service worker provides a [Response](Web-API-Response--3be930f95e.md) to
`FetchEvent.respondWith()`, the [Response.url](https://developer.mozilla.org/en-US/docs/Web/API/Response/url) value will be
propagated to the intercepted network request as the final resolved URL. If the
[Response.url](https://developer.mozilla.org/en-US/docs/Web/API/Response/url) value is the empty string, then the
[FetchEvent.request.url](https://developer.mozilla.org/en-US/docs/Web/API/Request/url) is used as the final URL.

In the past the [FetchEvent.request.url](https://developer.mozilla.org/en-US/docs/Web/API/Request/url) was used as the
final URL in all cases. The provided [Response.url](https://developer.mozilla.org/en-US/docs/Web/API/Response/url) was effectively
ignored.

This means, for example, if a service worker intercepts a stylesheet or worker script,
then the provided [Response.url](https://developer.mozilla.org/en-US/docs/Web/API/Response/url) will be used to resolve any relative
[@import](../web-css/Web-CSS-Reference-At-rules--import--95293e565f.md) or
[importScripts()](Web-API-WorkerGlobalScope-importScripts--a3babe0af0.md) subresource loads
([Firefox bug 1222008](https://bugzil.la/1222008)).

For most types of network request this change has no impact because you can't observe
the final URL. There are a few, though, where it does matter:

- If a [fetch()](Web-API-Window-fetch--920006feb5.md) is intercepted,
  then you can observe the final URL on the result's [Response.url](https://developer.mozilla.org/en-US/docs/Web/API/Response/url).
- If a [worker](Web-API-Web_Workers_API--375311b38e.md) script is
  intercepted, then the final URL is used to set
  [`self.location`](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/location)
  and used as the base URL for relative URLs in the worker script.
- If a stylesheet is intercepted, then the final URL is used as the base URL for
  resolving relative [@import](../web-css/Web-CSS-Reference-At-rules--import--95293e565f.md) loads.

Note that navigation requests for [Windows](Web-API-Window--0813be973f.md) and
[iframes](Web-API-HTMLIFrameElement--cd95a900af.md) do NOT use the final URL. The way the HTML
specification handles redirects for navigations ends up using the request URL for the
resulting [Window.location](Web-API-Window-location--ecdb89d87d.md). This means sites can still provide an
"alternate" view of a web page when offline without changing the user-visible URL.

## Examples

This fetch event tries to return a response from the cache API, falling back to the
network otherwise.

```js
addEventListener("fetch", (event) => {
  // Prevent the default, and handle the request ourselves.
  event.respondWith(
    (async () => {
      // Try to get the response from a cache.
      const cachedResponse = await caches.match(event.request);
      // Return it if we found one.
      if (cachedResponse) return cachedResponse;
      // If we didn't find a match in the cache, use the network.
      return fetch(event.request);
    })(),
  );
});
```

> [!NOTE]
> [caches.match()](Web-API-CacheStorage-match--bc51398c12.md) is a
> convenience method. Equivalent functionality is to call
> [cache.match()](Web-API-Cache-match--2b3b1d5b98.md) on each cache (in the order returned by
> [caches.keys()](Web-API-CacheStorage-keys--d2ed1ba7fd.md)) until a
> [Response](Web-API-Response--3be930f95e.md) is returned.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/respondWith)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/respondWith)

## See also

- [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md)
