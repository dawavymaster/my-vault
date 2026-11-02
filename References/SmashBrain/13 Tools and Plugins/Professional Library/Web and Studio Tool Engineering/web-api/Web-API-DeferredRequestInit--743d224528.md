---
title: MDN — DeferredRequestInit
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DeferredRequestInit
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 60ea3b10dc75409818bdadd3fe728f942b8a5911d22bd9516c4db355e7aad692
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 267
upstream_status:
- experimental
---

# MDN — DeferredRequestInit

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) · [Using Deferred Fetch](Web-API-Fetch_API-Using_Deferred_Fetch--ed6d5a6e4f.md) · [Request](Web-API-Request--770242b0f7.md) · [RequestInit](Web-API-RequestInit--7425107633.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DeferredRequestInit) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/deferredrequestinit/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/deferredrequestinit/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Window.fetchLater`

## Reference text

[MDN DefaultAPISidebar — Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/DeferredRequestInit)[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/DeferredRequestInit)

The **`DeferredRequestInit`** dictionary of the [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) represents the set of options that can be used to configure a deferred fetch request.

The `DeferredRequestInit` object is passed directly into the [window.fetchLater()](Web-API-Window-fetchLater--a7ee7fe3c7.md) function call as the second argument.

## Instance properties

This dictionary extends the [RequestInit](Web-API-RequestInit--7425107633.md) dictionary with the addition of the following properties:

- `activateAfter` *[optional]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating a timeout in milliseconds after which the fetch request should be sent. The fetch can be sent earlier on navigating away. The _actual_ sending time is unknown, as the browser may wait for a longer or shorter time, for example, to optimize the batching of deferred fetches. If the `activateAfter` property is not provided, the deferred fetch waits until the end of the page visit (including entering the [bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md)).

### Exceptions

- [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Raised when a negative `activateAfter` is provided.

## Examples

### Defer a `GET` request until the page is destroyed or enters the bfcache

In this example, no `DeferredRequestInit` object is provided and no timeout is used:

```js
fetchLater("/send_beacon");
```

### Defer a `POST` request for around 1 minute

In this example we create a [Request](Web-API-Request--770242b0f7.md), and provide an `activateAfter` value to delay sending the request for 60,000 milliseconds (or one minute):

```js
fetchLater("/send_beacon", {
  method: "POST",
  body: getBeaconData(),
  activateAfter: 60000, // 1 minute
});
```

> [!NOTE]
> The actual sending time is unknown, as the browser may wait for a longer or shorter period of time, for example to optimize batching of deferred fetches.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DeferredRequestInit)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DeferredRequestInit)

## See also

- [Using Deferred Fetch](Web-API-Fetch_API-Using_Deferred_Fetch--ed6d5a6e4f.md)
- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
