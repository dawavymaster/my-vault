---
title: MDN — RequestInit
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RequestInit
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 788f4bab46fbb74e2b26253b45566524a93d049cee5b3bb920a81fabfd0c94be
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2325
---

# MDN — RequestInit

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Base64](../glossary/Glossary-Base64--04edb03913.md) · [Cross-site request forgery (CSRF)](../glossary/Glossary-CSRF--b408b798ab.md) · [Transport Layer Security (TLS)](../glossary/Glossary-TLS--e0a20952b0.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [Blob](Web-API-Blob--ebae84163e.md) · [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RequestInit) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/requestinit/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/requestinit/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- spec-urls: `https://fetch.spec.whatwg.org/#requestinit`

## Reference text

The **`RequestInit`** dictionary of the [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) represents the set of options that can be used to configure a [fetch request](Web-API-Window-fetch--920006feb5.md).

You can pass a `RequestInit` object into the [Request()](Web-API-Request-Request--407a86aee6.md) constructor, or directly into the [`fetch()`](Web-API-Window-fetch--920006feb5.md) function call.

You can also construct a `Request` with a `RequestInit`, and pass the `Request` to a `fetch()` call along with another `RequestInit`. If you do this, and the same option is set in both places, then the value passed directly into `fetch()` is used.

## Instance properties

- `attributionReporting` *[optional]* *[deprecated]*
  - : Indicates that you want the request's response to be able to register a JavaScript-based [attribution source](https://developer.mozilla.org/en-US/docs/Web/API/Attribution_Reporting_API/Registering_sources#javascript-based_event_sources) or [attribution trigger](https://developer.mozilla.org/en-US/docs/Web/API/Attribution_Reporting_API/Registering_triggers#javascript-based_attribution_triggers). `attributionReporting` is an object containing the following properties:
    - `eventSourceEligible`
      - : A boolean. If set to `true`, the request's response is eligible to register an attribution source. If set to `false`, it isn't.
    - `triggerEligible`
      - : A boolean. If set to `true`, the request's response is eligible to register an attribution trigger. If set to `false`, it isn't.

    See the [Attribution Reporting API](https://developer.mozilla.org/en-US/docs/Web/API/Attribution_Reporting_API) for more details.

- `body` *[optional]*
  - : The request body contains content to send to the server, for example in a [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) or [PUT](../web-http/Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) request. It is specified as an instance of any of the following types:
    - a string
    - [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)
    - [Blob](Web-API-Blob--ebae84163e.md)
    - [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md)
    - [File](Web-API-File--8e419181af.md)
    - [FormData](Web-API-FormData--8065b9d797.md)
    - [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)
    - [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md)
    - [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md)

    See [Setting a body](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md) for more details.

- `browsingTopics` *[optional]* *[deprecated]*
  - : A boolean specifying that the selected topics for the current user should be sent in a [Sec-Browsing-Topics](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Browsing-Topics) header with the associated request.

- `cache` *[optional]*
  - : The [cache mode](Web-API-Request-cache--c583562ccb.md) you want to use for the request. This may be any one of the following values:
    - `default`
      - : The browser looks in its HTTP cache for a response matching the request.
        - If there is a match and it is [fresh](../web-http/Web-HTTP-Guides-Caching--c7a858d8c2.md), it will be returned from the cache.
        - If there is a match but it is [stale](../web-http/Web-HTTP-Guides-Caching--c7a858d8c2.md), the browser will make a [conditional request](../web-http/Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) to the remote server. If the server indicates that the resource has not changed, it will be returned from the cache. Otherwise the resource will be downloaded from the server and the cache will be updated.
        - If there is no match, the browser will make a normal request, and will update the cache with the downloaded resource.

    - `no-store`
      - : The browser fetches the resource from the remote server without first looking in the cache, _and will not_ update the cache with the downloaded resource.
    - `reload`
      - : The browser fetches the resource from the remote server without first looking in the cache, _but then will_ update the cache with the downloaded resource.
    - `no-cache`
      - : The browser looks in its HTTP cache for a response matching the request.
        - If there is a match, _fresh or stale,_ the browser will make a [conditional request](../web-http/Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) to the remote server. If the server indicates that the resource has not changed, it will be returned from the cache. Otherwise the resource will be downloaded from the server and the cache will be updated.
        - If there is no match, the browser will make a normal request, and will update the cache with the downloaded resource.

    - `force-cache`
      - : The browser looks in its HTTP cache for a response matching the request.
        - If there is a match, _fresh or stale_, it will be returned from the cache.
        - If there is no match, the browser will make a normal request, and will update the cache with the downloaded resource.

    - `only-if-cached`
      - : The browser looks in its HTTP cache for a response matching the request. *[experimental]*
        - If there is a match, _fresh or stale_, it will be returned from the cache.
        - If there is no match, a network error is returned.

    The `"only-if-cached"` mode can only be used if the request's [`mode`](Web-API-Request-mode--ccf8750b05.md) is `"same-origin"`. Cached redirects will be followed if the request's `redirect` property is `"follow"` and the redirects do not violate the `"same-origin"` mode.

- `credentials` *[optional]*
  - : Controls whether or not the browser sends credentials with the request, as well as whether any **`Set-Cookie`** response headers are respected. Credentials are cookies, [TLS](../glossary/Glossary-TLS--e0a20952b0.md) client certificates, or authentication headers containing a username and password. This option may be any one of the following values:
    - `omit`
      - : Never send credentials in the request or include credentials in the response.
    - `same-origin`
      - : Only send and include credentials for same-origin requests.
    - `include`
      - : Always include credentials, even for cross-origin requests.

    Including credentials in cross-origin requests can make a site vulnerable to [CSRF](../glossary/Glossary-CSRF--b408b798ab.md) attacks, so even if `credentials` is set to `include`, the server must also agree to their inclusion by including the [Access-Control-Allow-Credentials](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Credentials--d058f663e6.md) in its response. Additionally, in this situation the server must explicitly specify the client's origin in the [Access-Control-Allow-Origin](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md) response header (that is, `*` is not allowed).

    See [Including credentials](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md) for more details.

    Defaults to `same-origin`.

- `duplex` *[optional]* *[experimental]*
  - : Controls duplex behavior of the request. If this is present it must have the value `half`, meaning that the browser must send the entire request before processing the response.

    This option must be present when [`body`](#body) is a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md).

- `headers` *[optional]*
  - : Any headers you want to add to your request, contained
    within a [Headers](Web-API-Headers--e883701e06.md) object or an object literal whose keys are the names of headers and whose values are the header values.

    Many headers are set automatically by the browser and can't be set by a script: these are called [Forbidden request headers](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header).

    If the `mode` option is set to `no-cors`, you can only set [CORS-safelisted request headers](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20request%20header).

    See [Setting headers](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md) for more details.

- `integrity` *[optional]*
  - : Contains the [subresource integrity](../web-security/Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md)
    value of the request.

    This will be checked when the resource is fetched, just as it would be when the [`integrity`](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) attribute is set on a [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element. The browser will compute the [hash](https://developer.mozilla.org/en-US/docs/Glossary/hash%20function) of the fetched resource using the specified algorithm, and if the result does not match the value specified, the browser will reject the fetch request with a network error.

    The format of this option is `<hash-algo>-<hash-source>` where:
    - `<hash-algo>` is one of the following values: `sha256`, `sha384`, or `sha512`
    - `<hash-source>` is the [Base64-encoding](../glossary/Glossary-Base64--04edb03913.md) of the result of hashing the resource with the specified hash algorithm.

    Defaults to an empty string.

- `keepalive` *[optional]*
  - : A boolean.
    When set to `true`, the browser will not abort the associated request if the page that initiated it is unloaded before the request is complete.
    This enables a [fetch()](Web-API-Window-fetch--920006feb5.md) request to send analytics at the end of a session even if the user navigates away from or closes the page.

    This has some advantages over using [Navigator.sendBeacon()](Web-API-Navigator-sendBeacon--f0f9338245.md) for the same purpose.
    For example, you can use HTTP methods other than [`POST`](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md), customize request properties, and access the server response via the fetch [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) fulfillment.
    It is also available in [service workers](Web-API-Service_Worker_API--dd1581f80f.md).

    The body size for `keepalive` requests is limited to 64 kibibytes.

    Defaults to `false`.

- `method` *[optional]*
  - : The [request method](../web-http/Web-HTTP-Reference-Methods--8deb07e25e.md).

    Defaults to [GET](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md).

- `mode` *[optional]*
  - : Sets cross-origin behavior for the request. One of the following values:
    - `same-origin`
      - : Disallows cross-origin requests. If a `same-origin` request is sent to a different origin, the result is a network error.

    - `cors`
      - : If the request is cross-origin then it will use the [Cross-Origin Resource Sharing (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md) mechanism. Only [CORS-safelisted response headers](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20response%20header) are exposed in the response.

    - `no-cors`
      - : Disables CORS for cross-origin requests. This option comes with the following restrictions:
        - The method may only be one of `HEAD`, `GET` or `POST`.
        - The headers may only be [CORS-safelisted request headers](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20request%20header), with the additional restriction that the [Range](../web-http/Web-HTTP-Reference-Headers-Range--12573fa401.md) header is also not allowed. This also applies to any headers added by service workers.
        - The response is _opaque_, meaning that its headers and body are not available to JavaScript, and its [status code](Web-API-Response-status--cf1a13f0a0.md) is always `0`.

        The main application for `no-cors` is for a service worker: although the response to a `no-cors` request can't be read by JavaScript, it can be cached by a service worker and then used as a response to an intercepted fetch request. Note that in this situation you don't know whether the request succeeded or not, so you should adopt a caching strategy which enables the cached response to be updated from the network (such as [cache first with cache refresh](../web-progressive_web_apps/Web-Progressive_web_apps-Guides-Caching--4fbe387757.md)).

    - `navigate`
      - : Used only by HTML navigation. A `navigate` request is created only while navigating between documents.

    See [Making cross-origin requests](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md) for more details.

    Defaults to `cors`.

- `priority` *[optional]*
  - : Specifies the priority of the fetch request relative to other requests of the same type. Must be one of the following:
    - `high`
      - : A high priority fetch request relative to other requests of the same type.
    - `low`
      - : A low priority fetch request relative to other requests of the same type.
    - `auto`
      - : No user preference for the fetch priority.
        It is used if no value is set or if an invalid value is set.

    Defaults to `auto`.

- `privateToken` *[optional]*
  - : An object containing options for initiating a [private state token](Web-API-Private_State_Token_API-Using--6df4178117.md) operation. Possible properties include:
    - `issuers`
      - : An array of strings containing the URLs of issuers that you want to forward redemption records for. This setting is ignored unless `operation` is set to `send-redemption-record`, in which case the `issuers` array must be included.
    - `operation`
      - : A string representing the type of token operation you want to initiate. When specifying the `privateToken` option, this property is mandatory. Possible values are:
        - `token-request`
          - : Initiates a [token request](Web-API-Private_State_Token_API-Using--6df4178117.md) operation.
        - `token-redemption`
          - : Initiates a [token redemption](Web-API-Private_State_Token_API-Using--6df4178117.md) operation.
        - `send-redemption-record`
          - : Initiates a [send redemption record](Web-API-Private_State_Token_API-Using--6df4178117.md) operation.
    - `refreshPolicy`
      - : An enumerated value that specifies the expected behavior when a non-expired redemption record for the current user and site has previously been set. This setting is ignored unless `operation` is set to `token-redemption`. Possible values are:
        - `none`
          - : The previously-set redemption record should be used, and a new one should not be issued. This is the default value.
        - `refresh`
          - : A new redemption record is always issued.
    - `version`
      - : A number indicating the version of the cryptographic protocol you wish to use when generating a token. Currently this is always set to `1`, which is the only version that the specification supports. When specifying the `privateToken` option, this property is mandatory.

- `redirect` *[optional]*
  - : Determines the browser's behavior in case the server replies with a [redirect status](../web-http/Web-HTTP-Reference-Status--c471266999.md). One of the following values:
    - `follow`
      - : Automatically follow redirects.
    - `error`
      - : Reject the promise with a network error when a redirect status is returned.
    - `manual`
      - : Return a response with almost all fields filtered out, to enable a service worker to store the response and later replay it.

    Defaults to `follow`.

- `referrer` *[optional]*
  - : A string specifying the value to use for the request's [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header. One of the following:
    - A same-origin relative or absolute URL
      - : Set the `Referer` header to the given value. Relative URLs are resolved relative to the URL of the page that made the request.
    - An empty string
      - : Omit the `Referer` header.
    - `about:client`
      - : Set the `Referer` header to the default value for the context of the request (for example, the URL of the page that made the request).

    Defaults to `about:client`.

- `referrerPolicy` *[optional]*
  - : A string that sets a policy for the [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header. The syntax and semantics of this option are exactly the same as for the [Referrer-Policy](../web-http/Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md) header.
- `signal` *[optional]*
  - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md). If this option is set, the request can be canceled by calling [abort()](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort) on the corresponding `AbortController`.
- `targetAddressSpace` *[optional]*
  - : An enumerated value that specifies whether the request is intended to be a loopback, local, or public request. This controls how the user agent will handle mixed-content.
    Valid values are:
    - `local`
      - : The request is to a local address, which is only accessible on the local network; its target will differ on different networks. For example, `192.168.0.1`.
    - `loopback`
      - : The request is to a loopback address, which is only accessible on the local device; its target will differ on every device. For example, `127.0.0.1`, which is generally known as `localhost`.
    - `public`
      - : The request is to an address available from anywhere on the internet; its target is the same for all devices globally.

    See [Local Network Access](../web-security/Web-Security-Defenses-Local_network_access--6dce3c842d.md) for more information.

## Examples

### Passing options into `fetch()`

In this example we pass the `method`, `body`, and `headers` options directly into the [`fetch()`](Web-API-Window-fetch--920006feb5.md) method call:

```js
async function post() {
  const response = await fetch("https://example.org/post", {
    method: "POST",
    body: JSON.stringify({ username: "example" }),
    headers: {
      "Content-Type": "application/json",
    },
  });

  console.log(response.status);
}
```

### Passing options into the `Request()` constructor

In this example we create a [Request](Web-API-Request--770242b0f7.md), passing the same set of options into its constructor, and then pass the request into `fetch()`:

```js
async function post() {
  const request = new Request("https://example.org/post", {
    method: "POST",
    body: JSON.stringify({ username: "example" }),
    headers: {
      "Content-Type": "application/json",
    },
  });

  const response = await fetch(request);

  console.log(response.status);
}
```

### Passing options into both `Request()` and `fetch()`

In this example we create a [Request](Web-API-Request--770242b0f7.md), passing the `method`, `headers`, and `body` options into its constructor. We then pass the request into `fetch()` along with `body` and `referrer` options:

```js
async function post() {
  const request = new Request("https://example.org/post", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ username: "example1" }),
  });

  const response = await fetch(request, {
    body: JSON.stringify({ username: "example2" }),
    referrer: "",
  });

  console.log(response.status);
}
```

In this case the request will be sent with the following options:

- `method: "POST"`
- `headers: {"Content-Type": "application/json"}`
- `body: '{"username":"example2"}'`
- `referrer: ""`

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RequestInit)

## See also

- [Using Fetch](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md)
- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
