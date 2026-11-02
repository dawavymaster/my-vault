---
title: 'MDN — ServiceWorkerContainer: register() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/register
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: afb4b4875202fcb60176c8e4a42138eeacaa1a76184de7e6eb9341e38c4e0743
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1780
---

# MDN — ServiceWorkerContainer: register() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) · [ServiceWorkerContainer](Web-API-ServiceWorkerContainer--1569890662.md) · [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) · [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/register) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkercontainer/register/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkercontainer/register/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ServiceWorkerContainer.register`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

> [!WARNING]
> The `scriptURL` parameter passed to this method represents the URL of an external script loaded into a service worker.
> APIs like this are known as [injection sinks](Web-API-Trusted_Types_API--9ff0a779ed.md), and are potentially a vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks.
>
> You can mitigate this risk by having a [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) that restricts the locations from which scripts can be loaded, and by always assigning [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) objects instead of strings and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md).
> See [Security considerations](#security_considerations) for more information.

The **`register()`** method of the [ServiceWorkerContainer](Web-API-ServiceWorkerContainer--1569890662.md) interface creates or updates a [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) for the given scope.

## Syntax

```js-nolint
register(scriptURL)
register(scriptURL, options)
```

### Parameters

- `scriptURL`
  - : A [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) instance or a string defining the URL of the service worker script.
    The registered service worker file needs to be served with a valid [JavaScript media type](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md).
- `options` *[optional]*
  - : An object containing registration options. Currently available options are:
    - `scope`
      - : A string representing a URL that defines a service worker's registration scope; that is, what range of URLs a service worker can control.

        This is usually specified as a URL that is relative to the base URL of the site (e.g., `/some/path/`), so that the resolved scope is the same irrespective of what page the registration code is called from.
        The default `scope` for a service worker registration is the directory where the service worker script is located (resolving `./` against `scriptURL`).

        The scope should be used to specify documents that are in the same directory or more deeply nested than the service worker.
        If you need a broader scope, this can be permitted via the HTTP [Service-Worker-Allowed](../web-http/Web-HTTP-Reference-Headers-Service-Worker-Allowed--13dcb68666.md) header.
        See the [Examples](#examples) section for information on broadening the default scope of a service worker.

    - `type`
      - : A string specifying the type of worker to create.
        Valid values are:
        - `'classic'`
          - : The loaded service worker is in a standard script.
            This is the default.
        - `'module'`
          - : The loaded service worker is in an [ES module](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md) and the import statement is available on worker contexts.
            For ES module compatibility info, see the [browser compatibility data table for the `ServiceWorker` interface](Web-API-ServiceWorker--f41532192a.md).

    - `updateViaCache`
      - : A string indicating how the HTTP cache is used for service worker scripts resources during updates.
        Note: This only refers to the service worker script and its imports, not other resources fetched by these scripts.
        - `'all'`
          - : The HTTP cache will be queried for the main script, and all imported scripts. If no fresh entry is found in the HTTP cache, then the scripts are fetched from the network.
        - `'imports'`
          - : The HTTP cache will be queried for imports, but the main script will always be updated from the network. If no fresh entry is found in the HTTP cache for the imports, they're fetched from the network.
        - `'none'`
          - : The HTTP cache will not be used for the main script or its imports. All service worker script resources will be updated from the network.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) object.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : The `scriptURL` or `scope URL` is a failure.
    This can happen if the URL can't be resolved to a valid URL or uses a scheme that is not `http:` or `https`.
    It may also happen if `scriptURL` is not a [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL), and this is a requirement of the site's [Trusted Types Policy](Web-API-Trusted_Types_API--9ff0a779ed.md).

    The exception is also raised if the `scriptURL` or `scope URL` path contains the case-insensitive ASCII "%2F" (`/`) or "%5C" (`\`)

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The `scriptURL` is not a potentially trustworthy origin, such as `localhost` or an `https` URL.
    The `scriptURL` and scope are not same-origin with the registering page.

## Description

The **`register()`** method creates or updates a [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) for the given scope.
If successful, the registration associates the provided script URL to a _scope_, which is subsequently used for matching documents to a specific service worker.

A single registration is created for each unique scope.
If `register()` is called for a scope that has an existing registration, the registration is updated with any changes to the scriptURL or options.
If there are no changes, then the existing registration is returned.
Calling `register()` with the same scope and `scriptURL` does not restart the installation process, so it is generally safe to call this method unconditionally from a controlled page.
However, it does send a network request for the service worker script, which may put more load on the server.
If this is a concern, you can first check for an existing registration using [ServiceWorkerContainer.getRegistration()](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/getRegistration).

A document can potentially be within the scope of several registrations with different service workers and options.
The browser will associate the document with the matching registration that has the most specific scope.
This ensures that only one service worker runs for each document.

> [!NOTE]
> It is generally safer not to define registrations that have overlapping scopes.

### Security considerations

The `scriptURL` parameter specifies the script for the service worker, which can intercept network requests for pages within its scope and return responses that are fresh, cached, new, or modified.
If the input is provided by a user, this is a possible vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks.

It is extremely risky to accept and execute arbitrary URLs from untrusted origins.
A website should control what scripts that are allowed to run using a [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) with the [`worker-src`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-worker-src--42b5bbb2d0.md) directive (or a fallback defined in [`script-src`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-script-src--d56b966813.md) or [`default-src`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-default-src--e4204deec6.md)).
This can restrict scripts to those from the current origin, or a specific set of origins, or even particular files.

If you're using this property and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md) (using the [`require-trusted-types-for`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-require-truste--fc23fc9aef.md) CSP directive), you will need to always assign [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) objects instead of strings.
This ensures that the input is passed through a transformation function, which has the chance to reject or modify the URL before it is injected.

## Examples

The examples below should be read together to understand how service worker scope applies to a page.

Note that the first example shows how to use the method with trusted types.
The other examples omit this step for brevity.

### Using TrustedScriptURL

To mitigate the risk of XSS, we should always assign `TrustedScriptURL` instances to the `scriptURL` parameter.
We also need to do this if we're enforcing trusted types for other reasons and we want to allow some script sources that have been permitted (by `CSP: worker-src`).

Trusted types are not yet supported on all browsers, so first we define the [trusted types tinyfill](Web-API-Trusted_Types_API--9ff0a779ed.md).
This acts as a transparent replacement for the trusted types JavaScript API:

```js
if (typeof trustedTypes === "undefined")
  trustedTypes = { createPolicy: (n, rules) => rules };
```

Next we create a [TrustedTypePolicy](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy) that defines a [createScriptURL()](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy/createScriptURL) method for transforming input strings into [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) instances.

For the purpose of this example we'll assume that we want to allow a predefined set of URLs in the `scriptAllowList` array and log any other scripts.

```js
const scriptAllowList = [
  // Some list of allowed URLs
];
const policy = trustedTypes.createPolicy("script-url-policy", {
  createScriptURL(input) {
    if (scriptAllowList.includes(input)) {
      return input; // allow the script
    }
    console.log(`Script not in scriptAllowList: ${input}`);
    return ""; // Block the script
  },
});
```

Then we use the `policy` object to create a `TrustedScriptURL` object from a potentially unsafe input string:

```js
// The potentially malicious string
// We won't be including untrustedScript in our scriptAllowList array
const untrustedScript = "https://evil.example.com/service_worker.js";

// Create a TrustedScriptURL instance using the policy
const trustedScriptURL = policy.createScriptURL(untrustedScript);
```

We can now pass the `TrustedScriptURL` object into `register()`:

```js
navigator.serviceWorker.register(trustedScriptURL);
```

### Register a service worker with default scope

The following example uses the default value of `scope` by omitting it, which sets it to be the same location as the script URL.

Suppose the service worker code is at `example.com/sw.js`, and the registration code at `example.com/index.html`.
The service worker code will control `example.com/index.html`, as well as pages underneath it, like `example.com/product/description.html`.

```js
if ("serviceWorker" in navigator) {
  // Register a service worker hosted at the root of the
  // site using the default scope.
  navigator.serviceWorker.register("/sw.js").then(
    (registration) => {
      console.log("Service worker registration succeeded:", registration);
    },
    (error) => {
      console.error(`Service worker registration failed: ${error}`);
    },
  );
} else {
  console.error("Service workers are not supported.");
}
```

Note that we have registered the `scriptURL` relative to the site root rather than the current page.
This allows the same registration code to be used from any page.

### Register a service worker with an explicit default scope

The code below is almost identical, except we have specified the scope explicitly using `{ scope: "/" }`.
We've specified the scope as site-relative so the same registration code can be used from anywhere in the site.

```js
if ("serviceWorker" in navigator) {
  // declaring scope manually
  navigator.serviceWorker.register("./sw.js", { scope: "/" }).then(
    (registration) => {
      console.log("Service worker registration succeeded:", registration);
    },
    (error) => {
      console.error(`Service worker registration failed: ${error}`);
    },
  );
} else {
  console.error("Service workers are not supported.");
}
```

This scope is the same as the default scope, so the registration applies to exactly the same pages as the previous example.
Note that if we were to run this code after the previous example, browsers should recognize that we're updating an existing registration rather than a new one.

### Register a service worker using page-relative URLs

There is nothing to stop you from using page-relative URLs except that this makes it harder to move your pages around, and it is easy to accidentally create unwanted registrations if you do so.

In this example the service worker code is at `example.com/product/sw.js`, and the registration code at `example.com/product/description.html`.
We're using URLs that are relative to the current directory for the `scriptURL` and the `scope`, where the current directory is the base URL of the page that is calling `register()` (`example.com/product/`).
The service worker applies to resources under `example.com/product/`.

```js
if ("serviceWorker" in navigator) {
  // declaring scope manually
  navigator.serviceWorker.register("./sw.js", { scope: "./" }).then(
    (registration) => {
      console.log("Service worker registration succeeded:", registration);
    },
    (error) => {
      console.error(`Service worker registration failed: ${error}`);
    },
  );
} else {
  console.error("Service workers are not supported.");
}
```

### Using Service-Worker-Allowed to increase service worker scope

A service worker can't have a scope broader than its own location, unless the server specifies a broader maximum scope in a [Service-Worker-Allowed](../web-http/Web-HTTP-Reference-Headers-Service-Worker-Allowed--13dcb68666.md) header on the service worker script.
Use the `scope` option when you need a _narrower_ scope than the default.

The following code, if included in `example.com/index.html`, at the root of a site, would only apply to resources under `example.com/product`.

```js
if ("serviceWorker" in navigator) {
  // declaring scope manually
  navigator.serviceWorker.register("./sw.js", { scope: "/product/" }).then(
    (registration) => {
      console.log("Service worker registration succeeded:", registration);
    },
    (error) => {
      console.error(`Service worker registration failed: ${error}`);
    },
  );
} else {
  console.error("Service workers are not supported.");
}
```

As noted above, servers can change the default scope by setting the `Service-Worker-Allowed` header on the service worker script.
This allows the `scope` option to be set outside the path defined by the service worker's location.

The following code, if included in `example.com/product/index.html`, would apply to all resources under `example.com` if the server set the `Service-Worker-Allowed` header to `/` or `https://example.com/` when serving `sw.js`. If the server doesn't set the header, the service worker registration will fail, as the requested `scope` is too broad.

```js
if ("serviceWorker" in navigator) {
  // Declaring a broadened scope
  navigator.serviceWorker.register("./sw.js", { scope: "/" }).then(
    (registration) => {
      // The registration succeeded because the Service-Worker-Allowed header
      // had set a broadened maximum scope for the service worker script
      console.log("Service worker registration succeeded:", registration);
    },
    (error) => {
      // This happens if the Service-Worker-Allowed header doesn't broaden the scope
      console.error(`Service worker registration failed: ${error}`);
    },
  );
} else {
  console.error("Service workers are not supported.");
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/register)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerContainer/register)

## See also

- [ServiceWorkerRegistration: `unregister()` method](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/unregister)
- [Service worker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [Using service workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [Service-Worker-Allowed](../web-http/Web-HTTP-Reference-Headers-Service-Worker-Allowed--13dcb68666.md) HTTP header
