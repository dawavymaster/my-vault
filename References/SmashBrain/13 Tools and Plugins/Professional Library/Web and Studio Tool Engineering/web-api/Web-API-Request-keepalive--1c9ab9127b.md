---
title: 'MDN — Request: keepalive property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Request/keepalive
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 724ec7cfe0bdb6ec488ae70e1dcf1fbafc73b79c687ba25d58ad41ecafcdd4ef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 195
---

# MDN — Request: keepalive property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Navigator: sendBeacon() method](Web-API-Navigator-sendBeacon--f0f9338245.md) · [Request](Web-API-Request--770242b0f7.md) · [Request: Request() constructor](Web-API-Request-Request--407a86aee6.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) · [Window: fetch() method](Web-API-Window-fetch--920006feb5.md) · [HTTP: Hypertext Transfer Protocol](../web-http/Web-HTTP--b32a60486b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Request/keepalive) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/request/keepalive/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/request/keepalive/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Request.keepalive`

## Reference text

The **`keepalive`** read-only property of the [Request](Web-API-Request--770242b0f7.md) interface contains the request's `keepalive` setting (`true` or `false`), which indicates whether the browser will keep the associated request alive if the page that initiated it is unloaded before the request is complete.

This enables a [fetch()](Web-API-Window-fetch--920006feb5.md) request to, for example, send analytics at the end of a session even if the user navigates away from or closes the page.
This has some advantages over using [Navigator.sendBeacon()](Web-API-Navigator-sendBeacon--f0f9338245.md) for the same purpose, including allowing you to use HTTP methods other than [`POST`](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md), customize request properties, and access the server response via the fetch [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) fulfillment.
It is also available in [service workers](Web-API-Service_Worker_API--dd1581f80f.md).

## Value

A boolean value indicating the `keepalive` status of the request.

## Examples

### Create a Request with keepalive

In the following snippet, we create a new request using the [Request()](Web-API-Request-Request--407a86aee6.md) constructor with `keepalive` set to `true`, then save the `keepalive` value of the request in a variable:

```js
const options = {
  keepalive: true,
};

const myRequest = new Request("flowers.jpg", options);
let myKeepAlive = myRequest.keepalive; // true
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Request/keepalive)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Request/keepalive)

## See also

- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
