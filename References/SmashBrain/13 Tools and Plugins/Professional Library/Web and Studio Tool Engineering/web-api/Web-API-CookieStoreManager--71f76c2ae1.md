---
title: MDN — CookieStoreManager
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CookieStoreManager
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 76e58c2afc77d64f60a89eaf9d64daeae14dee52ef7ae8944fd185e87d8157ee
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 190
---

# MDN — CookieStoreManager

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CookieStoreManager: subscribe() method](Web-API-CookieStoreManager-subscribe--d853cad5f1.md) · [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CookieStoreManager) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cookiestoremanager/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cookiestoremanager/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CookieStoreManager`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`CookieStoreManager`** interface of the [Cookie Store API](https://developer.mozilla.org/en-US/docs/Web/API/Cookie%20Store%20API) allows service workers to subscribe to cookie change events. Call [subscribe()](Web-API-CookieStoreManager-subscribe--d853cad5f1.md) on a particular service worker registration to receive change events.

A `CookieStoreManager` has an associated [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md). Each service worker registration has a cookie change subscription list, which is a list of cookie change subscriptions each containing a name and URL. The methods in this interface allow the service worker to add and remove subscriptions from this list, and to get a list of all subscriptions.

To get a `CookieStoreManager`, call [ServiceWorkerRegistration.cookies](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/cookies).

## Instance methods

- [CookieStoreManager.getSubscriptions()](https://developer.mozilla.org/en-US/docs/Web/API/CookieStoreManager/getSubscriptions)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves to a list of the cookie change subscriptions for this service worker registration.
- [CookieStoreManager.subscribe()](Web-API-CookieStoreManager-subscribe--d853cad5f1.md)
  - : Subscribes to changes to cookies. It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves when the subscription is successful.
- [CookieStoreManager.unsubscribe()](https://developer.mozilla.org/en-US/docs/Web/API/CookieStoreManager/unsubscribe)
  - : Unsubscribes the registered service worker from changes to cookies. It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves when the operation is successful.

## Examples

In this example, the [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) represented by `registration` is subscribing to change events on the cookie named `"cookie1"` with a scope of `"/path1"`.

```js
const subscriptions = [{ name: "cookie1", url: `/path1` }];
await registration.cookies.subscribe(subscriptions);
```

If the [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) has subscribed to any cookies, then [getSubscriptions()](https://developer.mozilla.org/en-US/docs/Web/API/CookieStoreManager/getSubscriptions) will return a list of cookies represented by objects in the same format as used for the original subscription.

```js
const subscriptions = await self.registration.cookies.getSubscriptions();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CookieStoreManager)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CookieStoreManager)
