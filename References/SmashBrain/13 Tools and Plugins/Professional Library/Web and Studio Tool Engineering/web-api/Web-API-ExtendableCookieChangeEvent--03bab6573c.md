---
title: MDN — ExtendableCookieChangeEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ExtendableCookieChangeEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8ad45bc74a41c8a1d50135569a9b073526f6eaabe015aa61987445a004403e10
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 212
---

# MDN — ExtendableCookieChangeEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CookieStoreManager: subscribe() method](Web-API-CookieStoreManager-subscribe--d853cad5f1.md) · [ExtendableCookieChangeEvent: changed property](Web-API-ExtendableCookieChangeEvent-changed--f4b2366958.md) · [ExtendableCookieChangeEvent: deleted property](Web-API-ExtendableCookieChangeEvent-deleted--f7932064e8.md) · [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md) · [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableCookieChangeEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/extendablecookiechangeevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/extendablecookiechangeevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ExtendableCookieChangeEvent`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`ExtendableCookieChangeEvent`** interface of the [Cookie Store API](https://developer.mozilla.org/en-US/docs/Web/API/Cookie%20Store%20API) is the event type passed to [cookiechange](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/cookiechange_event) event fired at the [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) when any cookie changes occur which match the service worker's cookie change subscription list. A cookie change event consists of a cookie and a type (either "changed" or "deleted").

Cookie changes that cause the `ExtendableCookieChangeEvent` to be dispatched are:

- A cookie is newly created and not immediately removed, or if a cookies is replaced.
  In this case `type` is "changed".
- A cookie is newly created and immediately removed.
  In this case `type` is "deleted"
- A cookie is removed. In this case `type` is "deleted".

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableCookieChangeEvent)

## Constructor

- [ExtendableCookieChangeEvent()](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableCookieChangeEvent/ExtendableCookieChangeEvent)
  - : Creates a new `ExtendableCookieChangeEvent`.

## Instance properties

_This interface also inherits properties from [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md)._

- [ExtendableCookieChangeEvent.changed](Web-API-ExtendableCookieChangeEvent-changed--f4b2366958.md) *[read-only]*
  - : Returns an array containing the changed cookies.
- [ExtendableCookieChangeEvent.deleted](Web-API-ExtendableCookieChangeEvent-deleted--f7932064e8.md) *[read-only]*
  - : Returns an array containing the deleted cookies.

## Instance methods

_This interface also inherits methods from [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md)._

## Examples

In the below example, we use [CookieStoreManager.getSubscriptions()](https://developer.mozilla.org/en-US/docs/Web/API/CookieStoreManager/getSubscriptions) to get a list of existing subscriptions. (In service workers, a subscription is required in order to listen for events.) We unsubscribe from existing subscriptions using [CookieStoreManager.unsubscribe()](https://developer.mozilla.org/en-US/docs/Web/API/CookieStoreManager/unsubscribe), then subscribe to the cookie with a name of 'COOKIE_NAME' using [CookieStoreManager.subscribe()](Web-API-CookieStoreManager-subscribe--d853cad5f1.md). If that cookie is changed, the event listener logs the event to the console. This will be an `ExtendableCookieChangeEvent` object, with the [changed](Web-API-ExtendableCookieChangeEvent-changed--f4b2366958.md) or [deleted](Web-API-ExtendableCookieChangeEvent-deleted--f7932064e8.md) property containing the modified cookie.

```js
self.addEventListener("activate", (event) => {
  event.waitUntil(async () => {
    const subscriptions = await self.registration.cookies.getSubscriptions();

    await self.registration.cookies.unsubscribe(subscriptions);

    await self.registration.cookies.subscribe([
      {
        name: "COOKIE_NAME",
      },
    ]);
  });
});

self.addEventListener("cookiechange", (event) => {
  console.log(event);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableCookieChangeEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableCookieChangeEvent)
