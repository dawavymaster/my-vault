---
title: 'MDN — PerformanceResourceTiming: finalResponseHeadersStart property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/finalResponseHeadersStart
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 31ee6e668538ed86789a86a19dd4ba6397b1af5ab5e974fcfa725870d832ae31
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 285
---

# MDN — PerformanceResourceTiming: finalResponseHeadersStart property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Performance: getEntriesByType() method](Web-API-Performance-getEntriesByType--efaadc9085.md) · [PerformanceObserver: PerformanceObserver() constructor](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) · [PerformanceResourceTiming: firstInterimResponseStart property](Web-API-PerformanceResourceTiming-firstInterimResponseStart--5809d089e4.md) · [PerformanceResourceTiming: requestStart property](Web-API-PerformanceResourceTiming-requestStart--1ba7ebfbca.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/finalResponseHeadersStart) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceresourcetiming/finalresponseheadersstart/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceresourcetiming/finalresponseheadersstart/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PerformanceResourceTiming.finalResponseHeadersStart`

## Reference text

*[worker availability: see upstream page]*

The **`finalResponseHeadersStart`** read-only property returns a [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) immediately after the browser receives the first byte of the final document response (for example, [200 OK](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/200%20OK)) from the server.

This differs from **[requestStart](Web-API-PerformanceResourceTiming-requestStart--1ba7ebfbca.md)** (which may also be represented as **[firstInterimResponseStart](Web-API-PerformanceResourceTiming-firstInterimResponseStart--5809d089e4.md)**), as this starts from the first bytes of any response including interim responses (for example, 103 Early Hints) with the final response coming potentially much later.

When there are no interim responses, `requestStart` is the same as `finalResponseHeadersStart` and `firstInterimResponseStart` is 0.

There is no _end_ property for `finalResponseHeadersStart`.

## Value

The `finalResponseHeadersStart` property can have the following values:

- A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) immediately after the browser receives the first bytes of the final response from the server.
- `0` if the resource is a cross-origin request and no [Timing-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Timing-Allow-Origin) HTTP response header is used.

## Examples

### Measuring request time

The `finalResponseHeadersStart` and [requestStart](Web-API-PerformanceResourceTiming-requestStart--1ba7ebfbca.md) properties can be used to measure how long it takes for the browser to start receive the final response after the sending the request.

```js
const request = entry.finalResponseHeadersStart - entry.requestStart;
```

The following example uses a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) to notify of new `resource` performance entries as they are recorded in the browser's performance timeline. The `buffered` option is used for accessing entries from before the observer creation.

```js
const observer = new PerformanceObserver((list) => {
  list.getEntries().forEach((entry) => {
    const request = entry.finalResponseHeadersStart - entry.requestStart;
    if (request > 0) {
      console.log(`${entry.name}: final response time: ${request}ms`);
    }
  });
});

observer.observe({ type: "resource", buffered: true });
```

The following example uses [Performance.getEntriesByType()](Web-API-Performance-getEntriesByType--efaadc9085.md), which only shows `resource` performance entries present in the browser's performance timeline at the time you call the method.

```js
const resources = performance.getEntriesByType("resource");
resources.forEach((entry) => {
  const request = entry.finalResponseHeadersStart - entry.requestStart;
  if (request > 0) {
    console.log(`${entry.name}: final response time: ${request}ms`);
  }
});
```

The following example shows how to measure the time between the first and final response headers.

```js
const observer = new PerformanceObserver((list) => {
  list.getEntries().forEach((entry) => {
    const diff = entry.finalResponseHeadersStart - entry.responseStart;
    if ((entry.finalResponseHeadersStart > 0) & (diff > 0)) {
      console.log(
        `${entry.name}: time between first and final response start: ${diff}ms`,
      );
    }
  });
});

observer.observe({ type: "resource", buffered: true });
```

### Cross-origin timing information

If the value of the `finalResponseHeadersStart` property is `0`, the resource might be a cross-origin request. To allow seeing cross-origin timing information, the [Timing-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Timing-Allow-Origin) HTTP response header needs to be set.

For example, to allow `https://developer.mozilla.org` to see timing resources, the cross-origin resource should send:

```http
Timing-Allow-Origin: https://developer.mozilla.org
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/finalResponseHeadersStart)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/finalResponseHeadersStart)

## See also

- [Timing-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Timing-Allow-Origin)
- [firstInterimResponseStart](Web-API-PerformanceResourceTiming-firstInterimResponseStart--5809d089e4.md)
