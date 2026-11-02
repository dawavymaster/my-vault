---
title: MDN — Beacon API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Beacon_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 26ac44680ebfd1d85ecaf828e583df91869825721248248bace2d77250dc1982
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 268
---

# MDN — Beacon API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) · [FormData](Web-API-FormData--8065b9d797.md) · [Navigator: sendBeacon() method](Web-API-Navigator-sendBeacon--f0f9338245.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Beacon_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/beacon_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/beacon_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.Navigator.sendBeacon`

## Reference text

[MDN DefaultAPISidebar — Beacon](https://developer.mozilla.org/en-US/docs/Web/API/Beacon_API)

The **`Beacon`** API is used to send an asynchronous and non-blocking request to a web server. The request does not expect a response. Unlike requests made using [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) or the [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md), the browser guarantees to initiate beacon requests before the page is unloaded and to run them to completion.

The main use case for the Beacon API is to send analytics such as client-side events or session data to the server. Historically, websites have used [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) for this, but browsers do not guarantee to send these asynchronous requests in some circumstances (for example, if the page is about to be unloaded). To combat this, websites have resorted to various techniques, such as making the request synchronous, that have a bad effect on responsiveness. Because beacon requests are both asynchronous and guaranteed to be sent, they combine good performance characteristics and reliability.

For more details about the motivation for and usage of this API, see the documentation for the [navigator.sendBeacon()](Web-API-Navigator-sendBeacon--f0f9338245.md) method.

> [!NOTE]
> This API is _not available_ in [Web Workers](Web-API-Web_Workers_API--375311b38e.md) (not exposed via [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md)).

## Interfaces

This API defines a single method: [navigator.sendBeacon()](Web-API-Navigator-sendBeacon--f0f9338245.md).

The method takes two arguments, the URL and the data to send in the request. The data argument is optional and its type may be a string, an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md), a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md), a [Blob](Web-API-Blob--ebae84163e.md), a [FormData](Web-API-FormData--8065b9d797.md) object, or a [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md) object. If the browser successfully queues the request for delivery, the method returns `true`; otherwise, it returns `false`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Beacon_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Beacon_API)

## See also

- [Beacon standard](https://w3c.github.io/beacon/)
- [Beacon CanIUse data](https://caniuse.com/#search=beacon)
- [Intercepting beacons through service workers](https://ehsanakhgari.org/blog/2015-04-08/intercepting-beacons-through-service-workers/); Ehsan Akhgari; 2015-Apr-08
- <https://webkit.org/blog/8821/link-click-analytics-and-privacy/>
- [Beaconing in Practice](https://calendar.perfplanet.com/2020/beaconing-in-practice/)
