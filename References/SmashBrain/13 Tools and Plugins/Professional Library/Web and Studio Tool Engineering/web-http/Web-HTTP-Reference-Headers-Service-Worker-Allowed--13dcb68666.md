---
title: MDN — Service-Worker-Allowed header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Service-Worker-Allowed
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 003d5ef6b6f7ffbe8696aea3f60a792253663dae045f5eb3916f9fdd6fbe944e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 291
---

# MDN — Service-Worker-Allowed header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ServiceWorkerContainer: register() method](../web-api/Web-API-ServiceWorkerContainer-register--621eccdc62.md) · [ServiceWorkerRegistration](../web-api/Web-API-ServiceWorkerRegistration--8fe6151170.md) · [Service Worker API](../web-api/Web-API-Service_Worker_API--dd1581f80f.md) · [Using Service Workers](../web-api/Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Service-Worker-Allowed) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/service-worker-allowed/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/service-worker-allowed/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Service-Worker-Allowed`

## Reference text

The HTTP **`Service-Worker-Allowed`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) is used to broaden the path restriction for a service worker's default `scope`.

By default, the [`scope`](../web-api/Web-API-ServiceWorkerContainer-register--621eccdc62.md) for a service worker registration is the directory where the service worker script is located.
For example, if the script `sw.js` is located in `/js/sw.js`, it can only control URLs under `/js/` by default.
Servers can use the `Service-Worker-Allowed` header to allow a service worker to control URLs outside of its own directory.

A service worker intercepts all network requests within its scope, so you should avoid using overly-broad scopes unless necessary.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Service-Worker-Allowed: <scope>
```

## Directives

- `<scope>`
  - : A string representing a URL that defines a service worker's registration scope; that is, what range of URLs a service worker can control.

## Examples

### Using Service-Worker-Allowed to broaden service worker scope

The JavaScript example below is included in `example.com/product/index.html`, and attempts to [register](../web-api/Web-API-ServiceWorkerContainer-register--621eccdc62.md) a service worker with a scope that applies to all resources under `example.com/`.

```js
navigator.serviceWorker.register("./sw.js", { scope: "/" }).then(
  (registration) => {
    console.log("Install succeeded, scoped to '/'", registration);
  },
  (error) => {
    console.error(`Service worker registration failed: ${error}`);
  },
);
```

The HTTP response to the service worker's script resource request (`./sw.js`) includes the `Service-Worker-Allowed` header set to `/`:

```http
HTTP/1.1 200 OK
Date: Mon, 16 Dec 2024 14:37:20 GMT
Service-Worker-Allowed: /

// sw.js contents…
```

If the server doesn't set the header, the service worker registration will fail, as the `scope` option (`{ scope: "/" }`) requests a scope broader than the directory where the service worker script is located (`/product/sw.js`).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Service-Worker-Allowed)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Service-Worker-Allowed)

## See also

- [Service-Worker](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Service-Worker) header
- [Service worker API](../web-api/Web-API-Service_Worker_API--dd1581f80f.md)
- [ServiceWorkerRegistration](../web-api/Web-API-ServiceWorkerRegistration--8fe6151170.md)
- [Why is my service worker failing to register](../web-api/Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md) in _Using Service Workers_.
