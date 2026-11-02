---
title: 'MDN — Navigator: sendBeacon() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigator/sendBeacon
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 42a7b1d4ef47ecf9b545413ebadf4c2e4c5962a6f2492fa52fa17dfdf292863e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 800
---

# MDN — Navigator: sendBeacon() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Asynchronous](../glossary/Glossary-Asynchronous--68cc621ee8.md) · [Beacon API](Web-API-Beacon_API--69f8dc5a5b.md) · [Blob](Web-API-Blob--ebae84163e.md) · [Document: visibilitychange event](Web-API-Document-visibilitychange_event--5146f1b75c.md) · [FormData](Web-API-FormData--8065b9d797.md) · [RequestInit](Web-API-RequestInit--7425107633.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/sendBeacon) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/sendbeacon/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/sendbeacon/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Navigator.sendBeacon`

## Reference text

The **`navigator.sendBeacon()`**
method [asynchronously](../glossary/Glossary-Asynchronous--68cc621ee8.md) sends an [HTTP POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request containing a small amount of data to a web server.

It's intended to be used for
sending analytics data to a web server, and avoids some of the problems with
legacy techniques for sending analytics, such as the use of
[XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md).

> [!NOTE]
> For use cases that need the ability to send requests with methods other than `POST`, or to change any request properties, or that need access to the server response, instead use the [`fetch()`](Web-API-Window-fetch--920006feb5.md) method with [`keepalive`](Web-API-RequestInit--7425107633.md) set to true.

## Syntax

```js-nolint
sendBeacon(url)
sendBeacon(url, data)
```

### Parameters

- `url`
  - : The URL that will receive the _data_. Can be relative or absolute.
- `data` *[optional]*
  - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md), a [Blob](Web-API-Blob--ebae84163e.md), a string literal or object, a [FormData](Web-API-FormData--8065b9d797.md) or a [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md) object containing the data to send. The total size of queued data is limited to 64 KiB (65,536 bytes).

### Return value

Returns `true` if the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) successfully queued the `data` for transfer. Otherwise, it returns `false`.

## Description

This method is intended for analytics and diagnostics code to send data to a server.

A problem with sending analytics is that a site often wants to send analytics
when the user has finished with a page: for example, when the user navigates
to another page. In this situation the browser may be about to unload the page,
and in that case the browser may choose not to send asynchronous
[XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) requests.

In the past, web pages have tried to delay page unload long enough to send data. To do this they have
used workarounds such as:

- Submitting the data with a blocking synchronous `XMLHttpRequest` call.
- Creating an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element and setting its `src`. Most user agents will delay the unload to load the image.
- Creating a no-op loop for several seconds.

All these methods block unloading the document, which slows down navigation to the next page.
There's nothing the next page can do to avoid this, so the new page seems
slow, even though it's the fault of the previous page.

With the `sendBeacon()` method, the data is transmitted asynchronously when the user
agent has an opportunity to do so, without delaying unload or the next navigation.
This means:

- The data is sent reliably
- It's sent asynchronously
- It doesn't impact the loading of the next page

The data is sent as an [HTTP POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request.

The limitation, however, is that the payload size is limited to about 64 KiB. For larger data transfers, consider using `fetch()` instead.

### Sending analytics at the end of a session

Websites often want to send analytics or diagnostics to the server when the user has finished with the page.
The most reliable way to do this is to send the data on the [`visibilitychange`](Web-API-Document-visibilitychange_event--5146f1b75c.md) event:

```js
document.addEventListener("visibilitychange", () => {
  if (document.visibilityState === "hidden") {
    navigator.sendBeacon("/log", analyticsData);
  }
});
```

#### Legacy events

In the past, many websites have used the [unload](Web-API-Window-unload_event--c3a1465529.md), [beforeunload](Web-API-Window-beforeunload_event--10b47428bf.md), or [pagehide](Web-API-Window-pagehide_event--1f4c21f66a.md) events to send analytics at the end of a session.
However, this is unreliable. In many situations, especially on mobile, the browser will not fire these events. For example, they will not fire in the following situation:

1. The user loads the page and interacts with it.
2. When they are finished, they switch to a different app, instead of closing the tab.
3. Later, they close the browser app using the phone's app manager.

Additionally, the `unload` event is incompatible with the back/forward cache ([bfcache](https://web.dev/articles/bfcache))
implemented in modern browsers. Some browsers, such as Firefox, handle this incompatibility by excluding pages from the bfcache if they contain unload handlers,
thus hurting performance. Others, such as Safari and Chrome on Android, handle it by not firing the `unload` event when the user navigates to another page in the same tab.

Firefox will also exclude pages from the bfcache if they contain `beforeunload` handlers.

The `pagehide` event is not as problematic as `unload` or `beforeunload`, because it is compatible with the bfcache. However, it suffers from the same reliability problems as the other two events, so we recommend that developers should avoid it as well, and use only `visibilitychange`.

## Examples

The following example specifies a handler for the [visibilitychange](Web-API-Document-visibilitychange_event--5146f1b75c.md) event. The handler calls `sendBeacon()` to send analytics.

```js
document.addEventListener("visibilitychange", () => {
  if (document.visibilityState === "hidden") {
    navigator.sendBeacon("/log", analyticsData);
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/sendBeacon)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/sendBeacon)

## See also

- The [`visibilitychange`](Web-API-Document-visibilitychange_event--5146f1b75c.md) event.
- [Beacon API](Web-API-Beacon_API--69f8dc5a5b.md) overview page.
- [Don't lose user and app state, use Page Visibility](https://www.igvita.com/2015/11/20/dont-lose-user-and-app-state-use-page-visibility/) explains in
  detail why you should use `visibilitychange`, not
  `beforeunload`/`unload`.
- [Page Lifecycle API](https://developer.chrome.com/docs/web-platform/page-lifecycle-api#developer-recommendations-for-each-state) gives best-practices guidance on handling
  page lifecycle behavior in your web applications.
- [PageLifecycle.js](https://github.com/GoogleChromeLabs/page-lifecycle): a JavaScript library that deals with cross-browser inconsistencies in page lifecycle behavior.
- [Back/forward cache](https://web.dev/articles/bfcache) explains what the back/forward cache is, and its implications for various page lifecycle events.
