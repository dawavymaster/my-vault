---
title: 'MDN — Request: Request() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Request/Request
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 109eac4b2feafd193bb0ebd19db05d6d878e6bc863bc05e6cb12d52dacff71a3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 492
---

# MDN — Request: Request() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Node: baseURI property](Web-API-Node-baseURI--386fa301b5.md) · [Private State Token API](Web-API-Private_State_Token_API--728b985d14.md) · [Request](Web-API-Request--770242b0f7.md) · [Request: clone() method](Web-API-Request-clone--f4fae317e9.md) · [Request: mode property](Web-API-Request-mode--ccf8750b05.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Request/Request) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/request/request/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/request/request/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.Request.Request`

## Reference text

*[worker availability: see upstream page]*

The **`Request()`** constructor creates a new
[Request](Web-API-Request--770242b0f7.md) object.

## Syntax

```js-nolint
new Request(input)
new Request(input, options)
```

### Parameters

- `input`
  - : Defines the resource that you wish to fetch. This can either be:
    - A string containing the URL of the resource you want to fetch. The URL may be relative to the base URL, which is the document's [baseURI](Web-API-Node-baseURI--386fa301b5.md) in a window context, or [WorkerGlobalScope.location](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/location) in a worker context.
    - A [Request](Web-API-Request--770242b0f7.md) object, effectively creating a copy. Note the following
      behavioral updates to retain security while making the constructor less likely to
      throw exceptions:
      - If this object exists on another origin to the constructor call, the
        [Request.referrer](https://developer.mozilla.org/en-US/docs/Web/API/Request/referrer) is stripped out.
      - If this object has a [Request.mode](Web-API-Request-mode--ccf8750b05.md) of `navigate`,
        the `mode` value is converted to `same-origin`.

- `options` *[optional]*
  - : A [RequestInit](Web-API-RequestInit--7425107633.md) object containing any custom settings that you want to apply to the request.

    If you construct a new `Request` from an existing `Request`, any options you set in an _options_ argument for the new request replace any corresponding options set in the original `Request`. For example:

    ```js
    const oldRequest = new Request(
      "https://github.com/mdn/content/issues/12959",
      { headers: { From: "webmaster@example.org" } },
    );
    oldRequest.headers.get("From"); // "webmaster@example.org"
    const newRequest = new Request(oldRequest, {
      headers: { From: "developer@example.org" },
    });
    newRequest.headers.get("From"); // "developer@example.org"
    ```

### Exceptions

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - Use of the [Topics API](https://developer.mozilla.org/en-US/docs/Web/API/Topics_API) is specifically disallowed by a [browsing-topics](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/browsing-topics) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md), and `browsingTopics` is set to `true`.
    - Use of [Private State Token API](Web-API-Private_State_Token_API--728b985d14.md) operations is specifically disallowed by a [private-state-token-issuance](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/private-state-token-issuance) or [private-state-token-redemption](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/private-state-token-redemption) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md), and the `privateToken` option is specified, including a disallowed `privateToken.operation` type.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if:
    - The URL has credentials, such as `http://user:password@example.com`, or cannot be parsed.
    - The `privateToken` init option is specified, including a `privateToken.operation` type of `send-redemption-record`, and the `privateToken.issues` array was empty or not set, or one or more of the specified `issuers` are not trustworthy, HTTPS URLs.

## Examples

In our [Fetch Request example](https://github.com/mdn/dom-examples/tree/main/fetch/fetch-request) (see [Fetch Request live](https://mdn.github.io/dom-examples/fetch/fetch-request/)) we create a new `Request` object using the constructor, then fetch it using a [fetch()](Web-API-Window-fetch--920006feb5.md) call.
Since we are fetching an image, we run [Response.blob](Web-API-Response-blob--ed4032fdfe.md) on the response to give it the proper MIME type so it will be handled properly, then create an Object URL of it and display it in an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element.

```js
const myImage = document.querySelector("img");
const myRequest = new Request("flowers.jpg");

fetch(myRequest)
  .then((response) => response.blob())
  .then((response) => {
    const objectURL = URL.createObjectURL(response);
    myImage.src = objectURL;
  });
```

In our [Fetch Request with init example](https://github.com/mdn/dom-examples/tree/main/fetch/fetch-request-with-init) (see [Fetch Request init live](https://mdn.github.io/dom-examples/fetch/fetch-request-with-init/)) we do the same thing except that we pass in an _options_ object when we invoke `fetch()`.
In this case, we can set a [Cache-Control](../web-http/Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md) value to indicate what kind of cached responses we're okay with:

```js
const myImage = document.querySelector("img");
const reqHeaders = new Headers();

// A cached response is okay unless it's more than a week old.
reqHeaders.set("Cache-Control", "max-age=604800");

const options = {
  headers: reqHeaders,
};

// pass init as an "options" object with our headers
const req = new Request("flowers.jpg", options);

fetch(req).then((response) => {
  // …
});
```

Note that you could also pass `options` into the `fetch` call to get the same effect, e.g.:

```js
fetch(req, options).then((response) => {
  // …
});
```

You can also use an object literal as `headers` in `options`.

```js
const options = {
  headers: {
    "Cache-Control": "max-age=60480",
  },
};

const req = new Request("flowers.jpg", options);
```

You may also pass a [Request](Web-API-Request--770242b0f7.md) object to the `Request()`
constructor to create a copy of the Request (This is similar to calling the
[clone()](Web-API-Request-clone--f4fae317e9.md) method.)

```js
const copy = new Request(req);
```

> [!NOTE]
> This last usage is probably only useful in [ServiceWorkers](Web-API-Service_Worker_API--dd1581f80f.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Request/Request)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Request/Request)

## See also

- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
