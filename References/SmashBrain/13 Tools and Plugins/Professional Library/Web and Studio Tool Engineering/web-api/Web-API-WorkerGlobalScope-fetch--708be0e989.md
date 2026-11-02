---
title: 'MDN — WorkerGlobalScope: fetch() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/fetch
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: aea4c6a7bb1f0423bffeaa4003a056d356cd7c16fca5ec0ff2ab5ff07ce38ac4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 338
---

# MDN — WorkerGlobalScope: fetch() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) · [Node: baseURI property](Web-API-Node-baseURI--386fa301b5.md) · [Request](Web-API-Request--770242b0f7.md) · [Request: Request() constructor](Web-API-Request-Request--407a86aee6.md) · [RequestInit](Web-API-RequestInit--7425107633.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/fetch) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workerglobalscope/fetch/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workerglobalscope/fetch/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.fetch`

## Reference text

*[worker availability: see upstream page]*

The **`fetch()`** method of the [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) interface starts the process of fetching a resource from the network, returning a promise that is fulfilled once the response is available.

The promise resolves to the [Response](Web-API-Response--3be930f95e.md) object representing the response to your request.

A `fetch()` promise only rejects when the request fails, for example, because of a badly-formed request URL or a network error.
A `fetch()` promise _does not_ reject if the server responds with HTTP status codes that indicate errors (`404`, `504`, etc.).
Instead, a `then()` handler must check the [Response.ok](https://developer.mozilla.org/en-US/docs/Web/API/Response/ok) and/or [Response.status](Web-API-Response-status--cf1a13f0a0.md) properties.

The `fetch()` method is controlled by the `connect-src` directive of [Content Security Policy](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) rather than the directive of the resources it's retrieving.

> [!NOTE]
> The `fetch()` method's parameters are identical to those of the [Request()](Web-API-Request-Request--407a86aee6.md) constructor.

## Syntax

```js-nolint
fetch(resource)
fetch(resource, options)
```

### Parameters

- `resource`
  - : This defines the resource that you wish to fetch. This can either be:
    - A string or any other object with a [stringifier](https://developer.mozilla.org/en-US/docs/Glossary/stringifier) — including a [URL](Web-API-URL--0c7990c7b3.md) object — that provides the URL of the resource you want to fetch. The URL may be relative to the base URL, which is the document's [baseURI](Web-API-Node-baseURI--386fa301b5.md) in a window context, or [WorkerGlobalScope.location](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/location) in a worker context.
    - A [Request](Web-API-Request--770242b0f7.md) object.

- `options` *[optional]*
  - : A [RequestInit](Web-API-RequestInit--7425107633.md) object containing any custom settings that you want to apply to the request.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to a [Response](Web-API-Response--3be930f95e.md) object.

### Exceptions

- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The request was aborted due to a call to the [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController) [abort()](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort) method.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if use of the [Topics API](https://developer.mozilla.org/en-US/docs/Web/API/Topics_API) is specifically disallowed by a [browsing-topics](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/browsing-topics) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md), and a `fetch()` request was made with `browsingTopics: true`.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : An error when the fetch operation could not be performed.
    See [Window.fetch()](Web-API-Window-fetch--920006feb5.md) exceptions for a list of reasons why this error can occur.

## Examples

See [fetch()](Web-API-Window-fetch--920006feb5.md) for examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/fetch)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/fetch)

## See also

- [Window.fetch()](Web-API-Window-fetch--920006feb5.md)
- [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md)
- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
