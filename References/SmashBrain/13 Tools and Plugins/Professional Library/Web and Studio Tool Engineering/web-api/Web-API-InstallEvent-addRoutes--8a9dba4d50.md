---
title: 'MDN — InstallEvent: addRoutes() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/InstallEvent/addRoutes
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: db27890594ac631732d91b7f5240ad8b797bd518fba0c4f9687485b673c3f1e3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 769
---

# MDN — InstallEvent: addRoutes() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cache](Web-API-Cache--8ee2b05d75.md) · [InstallEvent](Web-API-InstallEvent--d24f1898a1.md) · [Request: destination property](Web-API-Request-destination--0e9848a408.md) · [Request: mode property](Web-API-Request-mode--ccf8750b05.md) · [ServiceWorkerGlobalScope: fetch event](Web-API-ServiceWorkerGlobalScope-fetch_event--3c9b3886d3.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/InstallEvent/addRoutes) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/installevent/addroutes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/installevent/addroutes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.InstallEvent.addRoutes`

## Reference text

The **`addRoutes()`** method of the [InstallEvent](Web-API-InstallEvent--d24f1898a1.md) interface specifies one or more static routes, which define rules for fetching specified resources that will be used even before service worker startup. This allows you to, for example, bypass a service worker in cases where you always want to fetch a resource from the network or a browser [Cache](Web-API-Cache--8ee2b05d75.md), and avoids the performance overhead of unnecessary service worker cycles.

## Syntax

```js-nolint
addRoutes(routerRules)
```

### Parameters

- `routerRules`
  - : A single object, or an array of one or more objects, representing rules for how certain resources should be fetched. Each `routerRules` object contains the following properties:
    - `condition`
      - : An object defining one or more conditions that specify which resources should match this rule. The following properties can be included; if multiple properties are used, a resource must meet all specified conditions to match the rule.
        - `not` *[optional]*
          - : A `condition` object defining conditions that must explicitly **not** be met to match the rule. Conditions defined inside a `not` condition are mutually exclusive with other conditions.
        - `or` *[optional]*
          - : An array of `condition` objects. One set of these defined conditions must be met to match the rule. Conditions defined inside an `or` condition are mutually exclusive with other conditions.
        - `requestMethod` *[optional]*
          - : A string representing the [HTTP method](../web-http/Web-HTTP-Reference-Methods--8deb07e25e.md) a request should be sent by for it to match the rule, such as `"get"`, `"put"`, or `"head"`.
        - `requestMode` *[optional]*
          - : A string representing the [mode](Web-API-Request-mode--ccf8750b05.md) a request should have for it to match the rule, for example `"same-origin"`, `"no-cors"`, or `"cors"`.
        - `requestDestination` *[optional]*
          - : A string representing the [destination](Web-API-Request-destination--0e9848a408.md) of a request, i.e., what content type should be requested, for it to match the rule. Examples include `"audio"`, `"document"`, `"script"`, and `"worker"`.
        - `runningStatus` *[optional]*
          - : An enumerated value representing the required running status of the service worker for a request to match the rule. Values can be `"running"` or `"not-running"`.
        - `urlPattern` *[optional]*
          - : A [URLPattern](Web-API-URLPattern--92e0ae5ff2.md) instance, or a `URLPattern()` constructor [`input`](Web-API-URLPattern-URLPattern--96253b7c4d.md) pattern representing the URLs that match the rule. Regular expression capturing groups are not allowed, so [URLPattern.hasRegExpGroups](https://developer.mozilla.org/en-US/docs/Web/API/URLPattern/hasRegExpGroups) must be `false`.

    - `source`
      - : An enumerated value or an object specifying the source from which matching resources will be loaded. Possible enumerated values are:
        - `"cache"`
          - : Resources will be loaded from a browser [Cache](Web-API-Cache--8ee2b05d75.md).
        - `"fetch-event"`
          - : Resources will be loaded via the service worker's [fetch](Web-API-ServiceWorkerGlobalScope-fetch_event--3c9b3886d3.md) event handler. This can be combined with the `"runningStatus"` condition to load resources from a service worker if it is running and fall back to a static route on the network if it is not.
        - `"network"`
          - : Resources will be loaded from the network.
        - `"race-network-and-fetch-handler"`
          - : Attempts are made to load resources from the network and the service worker's [fetch](Web-API-ServiceWorkerGlobalScope-fetch_event--3c9b3886d3.md) event handler simultaneously. Whichever one completes first is used.

        The `source` value can also be set to an object containing a single property, `cacheName`, the value of which is a string representing the name of a browser [Cache](Web-API-Cache--8ee2b05d75.md). Matching resources will be loaded from this specific named cache if it exists.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with `undefined`.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if one or more of the rules objects inside `routerRules` is invalid, or has a `source` value of `"fetch-event"` when the associated service worker does not have a [fetch](Web-API-ServiceWorkerGlobalScope-fetch_event--3c9b3886d3.md) event handler. Also thrown if you try to combine `or` with another condition type.

## Examples

### Route specific requests to the network if the service worker is not running

In the following example, URLs that start with `/articles` are routed to the network if the service worker is not currently running:

```js
addEventListener("install", (event) => {
  event.addRoutes({
    condition: {
      urlPattern: "/articles/*",
      runningStatus: "not-running",
    },
    source: "network",
  });
});
```

### Route form post requests to the network

In the following example, [`POST`](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) requests to a form are sent directly to the network and bypass the service worker:

```js
addEventListener("install", (event) => {
  event.addRoutes({
    condition: {
      urlPattern: "/form/*",
      requestMethod: "post",
    },
    source: "network",
  });
});
```

### Route certain image type requests to a named cache

In the following example, the browser [Cache](Web-API-Cache--8ee2b05d75.md) named `"pictures"` is used for fetching files with extensions of `.png` or `.jpg`:

```js
addEventListener("install", (event) => {
  event.addRoutes({
    condition: {
      or: [{ urlPattern: "*.png" }, { urlPattern: "*.jpg" }],
    },
    source: {
      cacheName: "pictures",
    },
  });
});
```

> [!NOTE]
> If the cache does not exist, the browser defaults to using the network so that the requested resources can still be obtained provided the network is available.

You can't combine `or` with another condition — this results in a `TypeError`. If for example you wanted to match files with extensions of `.png` or `.jpg` but only when the `requestMethod` is `get`, you'd need to specify two separate conditions:

```js
addEventListener("install", (event) => {
  event.addRoutes(
    {
      condition: {
        urlPattern: "*.png",
        requestMethod: "get",
      },
      source: {
        cacheName: "pictures",
      },
    },
    {
      condition: {
        urlPattern: "*.jpg",
        requestMethod: "get",
      },
      source: {
        cacheName: "pictures",
      },
    },
  );
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/InstallEvent/addRoutes)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/InstallEvent/addRoutes)

## See also

- [InstallEvent](Web-API-InstallEvent--d24f1898a1.md)
- [`install` event](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/install_event)
- [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [Use the Service Worker Static Routing API to bypass the service worker for specific paths](https://developer.chrome.com/blog/service-worker-static-routing) on `developer.chrome.com` (2024)
