---
title: MDN — Cookie Store API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Cookie_Store_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 28857dc082e1f50d86d9dc282f8441c3ff2b2cfe50bba6ad7fbafb1725adbb01
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 342
---

# MDN — Cookie Store API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Asynchronous](../glossary/Glossary-Asynchronous--68cc621ee8.md) · [CookieChangeEvent](Web-API-CookieChangeEvent--fe64f4482b.md) · [CookieStore](Web-API-CookieStore--82757145a6.md) · [CookieStoreManager](Web-API-CookieStoreManager--71f76c2ae1.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: cookie property](Web-API-Document-cookie--d7837dab31.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Cookie_Store_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cookie_store_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cookie_store_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.CookieStore', 'api.CookieStoreManager']`
- spec-urls: `https://cookiestore.spec.whatwg.org/`

## Reference text

*[secure context required]*[MDN DefaultAPISidebar — Cookie Store API](https://developer.mozilla.org/en-US/docs/Web/API/Cookie_Store_API)*[worker availability: see upstream page]*

The **Cookie Store API** is an asynchronous API for managing cookies, available in windows and also [service workers](Web-API-Service_Worker_API--dd1581f80f.md).

## Concepts and Usage

The original method of getting and setting cookies involves working with [document.cookie](Web-API-Document-cookie--d7837dab31.md) to get and set cookie information as a string of key/value pairs.
In addition to this being cumbersome and error prone, it also has a host of issues in the context of modern web development.

The `document.cookie` interface is [synchronous](https://developer.mozilla.org/en-US/docs/Glossary/synchronous), single-threaded, and blocking. When writing a cookie you must wait for the browser to update the string of all cookies. In addition, the reliance on [document](Web-API-Document--50ea3a2869.md) means that cookies cannot be accessed by service workers, as they cannot access the `document` object.

The _Cookie Store API_ provides an updated method of managing cookies. It is [asynchronous](../glossary/Glossary-Asynchronous--68cc621ee8.md) and promise-based, therefore does not block the event loop. It does not rely on [Document](Web-API-Document--50ea3a2869.md) and so is available to service workers. The methods for getting and setting cookies also provide more feedback by way of error messages. This means that web developers do not have to set then immediately read back a cookie to check that setting was successful.

## Interfaces

- [CookieStore](Web-API-CookieStore--82757145a6.md) *[experimental]*
  - : The `CookieStore` interface enables getting and setting cookies.
- [CookieStoreManager](Web-API-CookieStoreManager--71f76c2ae1.md) *[experimental]*
  - : The `CookieStoreManager` interface provides a service worker registration to enable service workers to subscribe to cookie change events.
- [CookieChangeEvent](Web-API-CookieChangeEvent--fe64f4482b.md) *[experimental]*
  - : A `CookieChangeEvent` named `change` is dispatched against `CookieStore` objects in [Window](Web-API-Window--0813be973f.md) contexts when any script-visible cookies changes occur.
- [ExtendableCookieChangeEvent](Web-API-ExtendableCookieChangeEvent--03bab6573c.md)
  - : An `ExtendableCookieChangeEvent` named `cookiechange` is dispatched in [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) contexts when any script-visible cookie changes occur that match the service worker's cookie change subscription list.

### Extensions to other interfaces

- [ServiceWorkerGlobalScope.cookieStore](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/cookieStore) *[read-only]* *[experimental]*
  - : Returns a reference to the [CookieStore](Web-API-CookieStore--82757145a6.md) object associated with the service worker.
- [ServiceWorkerRegistration.cookies](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/cookies) *[read-only]* *[experimental]*
  - : Returns a reference to the [CookieStoreManager](Web-API-CookieStoreManager--71f76c2ae1.md) interface, which enables a web app to subscribe to and unsubscribe from cookie change events.
- [Window.cookieStore](https://developer.mozilla.org/en-US/docs/Web/API/Window/cookieStore) *[read-only]* *[experimental]*
  - : Returns a reference to the [CookieStore](Web-API-CookieStore--82757145a6.md) object for the current document context.
- [cookiechange](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/cookiechange_event) event *[experimental]*
  - : Fired when any cookie changes have occurred which match the service worker's cookie change subscription list.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Cookie_Store_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Cookie_Store_API)

## See also

- [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)
