---
title: MDN — Fetch API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 53994e932f1a3ee9375f6af27309d3f64efdd0b6b5753dedd2c6ff71df06ecf1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 427
---

# MDN — Fetch API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DeferredRequestInit](Web-API-DeferredRequestInit--743d224528.md) · [FetchEvent: respondWith() method](Web-API-FetchEvent-respondWith--2b40a27dff.md) · [Using Deferred Fetch](Web-API-Fetch_API-Using_Deferred_Fetch--ed6d5a6e4f.md) · [Using the Fetch API](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md) · [Headers](Web-API-Headers--e883701e06.md) · [Request](Web-API-Request--770242b0f7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fetch_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fetch_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.fetch', 'api.Window.fetchLater']`

## Reference text

[MDN DefaultAPISidebar — Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)

The Fetch API provides an interface for fetching resources (including across the network). It is a more powerful and flexible replacement for [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md).

## Concepts and usage

The Fetch API uses [Request](Web-API-Request--770242b0f7.md) and [Response](Web-API-Response--3be930f95e.md) objects (and other things involved with network requests), as well as related concepts such as CORS and the HTTP Origin header semantics.

For making a request and fetching a resource, use the [fetch()](Web-API-Window-fetch--920006feb5.md) method. It is a global method in both [Window](Web-API-Window--0813be973f.md) and [Worker](Web-API-WorkerGlobalScope--22f2def4ea.md) contexts. This makes it available in pretty much any context you might want to fetch resources in.

The `fetch()` method takes one mandatory argument, the path to the resource you want to fetch. It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to the [Response](Web-API-Response--3be930f95e.md) to that request — as soon as the server responds with headers — **even if the server response is an HTTP error status**. You can also optionally pass in an `init` options object as the second argument (see [Request](Web-API-Request--770242b0f7.md)).

Once a [Response](Web-API-Response--3be930f95e.md) is retrieved, there are a number of methods available to define what the body content is and how it should be handled.

You can create a request and response directly using the [Request()](Web-API-Request-Request--407a86aee6.md) and [Response()](Web-API-Response-Response--9d25c8b52d.md) constructors, but it's uncommon to do this directly. Instead, these are more likely to be created as results of other API actions (for example, [FetchEvent.respondWith()](Web-API-FetchEvent-respondWith--2b40a27dff.md) from service workers).

Find out more about using the Fetch API features in [Using Fetch](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md).

### Deferred Fetch

The [fetchLater()](Web-API-Window-fetchLater--a7ee7fe3c7.md) API enables a developer to request a _deferred fetch_, that can be sent after a specified period of time, or when the page is closed or navigated away from. See [Using Deferred Fetch](Web-API-Fetch_API-Using_Deferred_Fetch--ed6d5a6e4f.md).

## Interfaces

- [Window.fetch()](Web-API-Window-fetch--920006feb5.md) and [WorkerGlobalScope.fetch()](Web-API-WorkerGlobalScope-fetch--708be0e989.md)
  - : The `fetch()` method used to fetch a resource.
- [Window.fetchLater()](Web-API-Window-fetchLater--a7ee7fe3c7.md)
  - : Used to make a deferred fetch request.
- [DeferredRequestInit](Web-API-DeferredRequestInit--743d224528.md)
  - : Represents the set of options that can be used to configure a deferred fetch request.
- [FetchLaterResult](https://developer.mozilla.org/en-US/docs/Web/API/FetchLaterResult)
  - : Represents the result of requesting a deferred fetch.
- [Headers](Web-API-Headers--e883701e06.md)
  - : Represents response/request headers, allowing you to query them and take different actions depending on the results.
- [Request](Web-API-Request--770242b0f7.md)
  - : Represents a resource request.
- [Response](Web-API-Response--3be930f95e.md)
  - : Represents the response to a request.

## HTTP headers

- [deferred-fetch](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-deferred-fetch--4eb54ea8b2.md)
  - : Controls the [top-level quota](Web-API-Fetch_API-Using_Deferred_Fetch--ed6d5a6e4f.md) for the `fetchLater()` API.
- [deferred-fetch-minimal](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-deferred-fetch-mini--269d3498c5.md)
  - : Controls the [shared cross-origin subframe quota](Web-API-Fetch_API-Using_Deferred_Fetch--ed6d5a6e4f.md) for the `fetchLater()` API.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)

## See also

- [Using Fetch](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md)
- [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
- [Local network access](../web-security/Web-Security-Defenses-Local_network_access--6dce3c842d.md)
