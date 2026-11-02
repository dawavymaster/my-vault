---
title: 'MDN — CookieStoreManager: subscribe() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CookieStoreManager/subscribe
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c2e6f98f8527c271290b1204271f9ca557bf7ee8084666831264d65c30addcda
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 278
---

# MDN — CookieStoreManager: subscribe() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CookieStoreManager](Web-API-CookieStoreManager--71f76c2ae1.md) · [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CookieStoreManager/subscribe) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cookiestoremanager/subscribe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cookiestoremanager/subscribe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CookieStoreManager.subscribe`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`subscribe()`** method of the [CookieStoreManager](Web-API-CookieStoreManager--71f76c2ae1.md) interface subscribes a [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) to cookie change events.

Duplicate subscriptions are ignored: that is, if a service worker subscribes more than once to the same cookie, it will only receive each change notification once.

## Syntax

```js-nolint
subscribe(subscriptions)
```

### Parameters

- `subscriptions`
  - : An array of objects, each of which has the following properties:
    - `name` *[optional]*
      - : A string equal to the name of a cookie. If `name` is omitted, the service worker is subscribed to change events for all cookies that are in scope.
    - `url` *[optional]*
      - : A string equal to the URL of a cookie scope. This may be narrower than the scope of the service worker registration. If `url` is omitted, it defaults to the scope of the service worker registration.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) when the subscription completes.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the `url` is not a valid URL, or doesn't start with the service worker registration's [scope](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/scope).

## Examples

### Setting name and URL

In this example, the [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) represented by `registration` is subscribing to change events on the cookie named `"cookie1"` with a scope of `"/path1"`.

```js
// Subscribe to a specific cookie and URL
const subscriptions = [{ name: "cookie1", url: `/path1` }];
await registration.cookies.subscribe(subscriptions);
```

### Setting name only

In this example, we set only `name` and omit `url`: the subscription applies to all cookies named `cookie1` within the service worker's scope.

```js
// Subscribe to all cookies named "cookie1" in the registration scope
await registration.cookies.subscribe([{ name: "cookie1" }]);
```

### Setting URL only

In this example we set only `url`, and omit `name`: the subscription applies to all cookies within the specified URL scope.

```js
// Subscribe to all cookie changes within a specific path
await registration.cookies.subscribe([{ url: "/path/one/" }]);
```

### Subscribing to all cookies

In this example, both `name` and `url` are omitted. The subscription applies to all cookies within the service worker's scope.

```js
// Subscribe to all cookie changes within the entire registration scope
await registration.cookies.subscribe([{}]);
```

### Setting a URL outside the service worker's scope

If the URL is outside the service worker's scope, `subscribe()` will throw a `TypeError`.

```js example-bad
await registration.cookies.subscribe([
  { name: "cookie1", url: "/out-of-scope/" },
]);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CookieStoreManager/subscribe)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CookieStoreManager/subscribe)
