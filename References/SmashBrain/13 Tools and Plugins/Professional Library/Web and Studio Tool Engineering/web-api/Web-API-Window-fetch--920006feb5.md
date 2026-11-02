---
title: 'MDN — Window: fetch() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/fetch
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e2e599e73985197d838272bfe1e6891a5469f3639c3c7c58c84f49bcba8e62d6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 597
---

# MDN — Window: fetch() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) · [Using the Fetch API](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md) · [Node: baseURI property](Web-API-Node-baseURI--386fa301b5.md) · [Private State Token API](Web-API-Private_State_Token_API--728b985d14.md) · [Request](Web-API-Request--770242b0f7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/fetch) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/fetch/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/fetch/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.fetch`

## Reference text

The **`fetch()`** method of the [Window](Web-API-Window--0813be973f.md) interface starts the process of fetching a resource from the network, returning a promise that is fulfilled once the response is available.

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
  - : The request was aborted due to a call to the [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController)
    [abort()](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort) method.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - Use of the [Topics API](https://developer.mozilla.org/en-US/docs/Web/API/Topics_API) is specifically disallowed by a [browsing-topics](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/browsing-topics) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md), and `browsingTopics` is set to `true`.
    - Use of [Private State Token API](Web-API-Private_State_Token_API--728b985d14.md) operations is specifically disallowed by a [private-state-token-issuance](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/private-state-token-issuance) or [private-state-token-redemption](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/private-state-token-redemption) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md), and the `privateToken` option is specified, including a disallowed `privateToken.operation` type.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Can occur for the following reasons:
    - The requested URL is invalid.
    - The requested URL includes credentials (username and password).
    - The [RequestInit](Web-API-RequestInit--7425107633.md) object passed as the value of `options` included properties with invalid values.
    - The request is blocked by a permissions policy.
    - There is a network error (for example, because the device does not have connectivity).
    - The `privateToken` init option is specified, including a `privateToken.operation` type of `send-redemption-record`, and the `privateToken.issues` array was empty or not set, or one or more of the specified `issuers` are not trustworthy, HTTPS URLs.

## Examples

In our [Fetch Request example](https://github.com/mdn/dom-examples/tree/main/fetch/fetch-request) (see [Fetch Request live](https://mdn.github.io/dom-examples/fetch/fetch-request/)) we
create a new [Request](Web-API-Request--770242b0f7.md) object using the relevant constructor, then fetch it
using a `fetch()` call. Since we are fetching an image, we run
[Response.blob()](Web-API-Response-blob--ed4032fdfe.md) on the response to give it the proper MIME type so it will be
handled properly, then create an Object URL of it and display it in an
[img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element.

```js
const myImage = document.querySelector("img");

const myRequest = new Request("flowers.jpg");

window
  .fetch(myRequest)
  .then((response) => {
    if (!response.ok) {
      throw new Error(`HTTP error! Status: ${response.status}`);
    }

    return response.blob();
  })
  .then((response) => {
    myImage.src = URL.createObjectURL(response);
  });
```

In our [Fetch Request with init example](https://github.com/mdn/dom-examples/tree/main/fetch/fetch-request-with-init) (see [Fetch Request init live](https://mdn.github.io/dom-examples/fetch/fetch-request-with-init/)) we do the same thing except that we pass in an _options_ object when we invoke `fetch()`.
In this case, we can set a [Cache-Control](../web-http/Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md) value to indicate what kind of cached responses we're okay with:

```js
const myImage = document.querySelector("img");
const reqHeaders = new Headers();

// A cached response is okay unless it's more than a week old
reqHeaders.set("Cache-Control", "max-age=604800");

const options = {
  headers: reqHeaders,
};

// Pass init as an "options" object with our headers.
const req = new Request("flowers.jpg", options);

fetch(req).then((response) => {
  // …
});
```

You could also pass the `init` object in with the `Request` constructor to get the same effect:

```js
const req = new Request("flowers.jpg", options);
```

You can also use an object literal as `headers` in `init`:

```js
const options = {
  headers: {
    "Cache-Control": "max-age=60480",
  },
};

const req = new Request("flowers.jpg", options);
```

The [Using fetch](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md) article provides more examples of using `fetch()`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/fetch)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/fetch)

## See also

- [WorkerGlobalScope.fetch()](Web-API-WorkerGlobalScope-fetch--708be0e989.md)
- [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md)
- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
