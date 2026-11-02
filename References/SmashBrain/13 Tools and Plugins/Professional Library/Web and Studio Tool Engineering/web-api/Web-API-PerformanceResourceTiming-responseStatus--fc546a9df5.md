---
title: 'MDN — PerformanceResourceTiming: responseStatus property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/responseStatus
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8440bfc211cf4d7c0690ea1c685cce59ff2fb42ca714845e6aacba68f99aaaf9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 255
---

# MDN — PerformanceResourceTiming: responseStatus property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) · [Performance: getEntriesByType() method](Web-API-Performance-getEntriesByType--efaadc9085.md) · [PerformanceObserver: PerformanceObserver() constructor](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) · [PerformanceResourceTiming: transferSize property](Web-API-PerformanceResourceTiming-transferSize--f2f61d8004.md) · [Response: status property](Web-API-Response-status--cf1a13f0a0.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/responseStatus) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceresourcetiming/responsestatus/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceresourcetiming/responsestatus/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PerformanceResourceTiming.responseStatus`

## Reference text

*[worker availability: see upstream page]*

The **`responseStatus`** read-only property represents the HTTP response status code returned when fetching the resource.

This property maps to [Response.status](Web-API-Response-status--cf1a13f0a0.md) from the [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md).

## Value

The `responseStatus` property can have the following values:

- A number indicating the [HTTP response status code](../web-http/Web-HTTP-Reference-Status--c471266999.md) returned when fetching the resource.
- `0` if the [CORS](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md) check fails.
- `0` for cross-origin [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) objects.

## Examples

### Checking if a cache was hit

The `responseStatus` property can be used to check for cached resources with a [304](../web-http/Web-HTTP-Reference-Status-304--20b448d92b.md) `Not Modified` response status code.

Example using a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md), which notifies of new `resource` performance entries as they are recorded in the browser's performance timeline. Use the `buffered` option to access entries from before the observer creation.

```js
const observer = new PerformanceObserver((list) => {
  list.getEntries().forEach((entry) => {
    if (entry.responseStatus === 304) {
      console.log(`${entry.name} was loaded from cache`);
    }
  });
});

observer.observe({ type: "resource", buffered: true });
```

Example using [Performance.getEntriesByType()](Web-API-Performance-getEntriesByType--efaadc9085.md), which only shows `resource` performance entries present in the browser's performance timeline at the time you call this method:

```js
const resources = performance.getEntriesByType("resource");
resources.forEach((entry) => {
  if (entry.responseStatus === 304) {
    console.log(`${entry.name} was loaded from cache`);
  }
});
```

Alternatively, if `responseStatus` is not available, you can check if the [transferSize](Web-API-PerformanceResourceTiming-transferSize--f2f61d8004.md) property returned `0`.

### Cross-origin response status codes

If the value of the `responseStatus` property is `0`, the resource might be a cross-origin request. To allow seeing cross-origin response status codes, the [CORS](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md) [Access-Control-Allow-Origin](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md) HTTP response header needs to be set.

For example, to allow `https://developer.mozilla.org` to see response status codes, the cross-origin resource should send:

```http
Access-Control-Allow-Origin: https://developer.mozilla.org
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/responseStatus)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/responseStatus)

## See also

- [HTTP response status code](../web-http/Web-HTTP-Reference-Status--c471266999.md)
- [Response.status](Web-API-Response-status--cf1a13f0a0.md)
- [CORS](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
