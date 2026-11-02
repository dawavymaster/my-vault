---
title: 'MDN — PerformanceResourceTiming: secureConnectionStart property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/secureConnectionStart
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5b8fefdf9f561f1239fcf97330acb63aa7621aa3c24cf489afb4dea99e8027c1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 240
---

# MDN — PerformanceResourceTiming: secureConnectionStart property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Performance: getEntriesByType() method](Web-API-Performance-getEntriesByType--efaadc9085.md) · [PerformanceObserver: PerformanceObserver() constructor](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) · [PerformanceResourceTiming: requestStart property](Web-API-PerformanceResourceTiming-requestStart--1ba7ebfbca.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/secureConnectionStart) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceresourcetiming/secureconnectionstart/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceresourcetiming/secureconnectionstart/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PerformanceResourceTiming.secureConnectionStart`

## Reference text

*[worker availability: see upstream page]*

The **`secureConnectionStart`** read-only property returns a [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) immediately before the browser starts the handshake process to secure the current connection. If a secure connection is not used, the property returns zero.

## Value

The `secureConnectionStart` property can have the following values:

- A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the time immediately before the browser starts the handshake process to secure the current connection if the resource is fetched over a secure connection.
- `0` if no secure connection is used.
- `0` if the resource was instantaneously retrieved from a cache.
- `0` if the resource is a cross-origin request and no [Timing-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Timing-Allow-Origin) HTTP response header is used.

## Examples

### Measuring TLS negotiation time

The `secureConnectionStart` and [requestStart](Web-API-PerformanceResourceTiming-requestStart--1ba7ebfbca.md) properties can be used to measure how long it takes for the TLS negotiation to happen.

```js
const tls = entry.requestStart - entry.secureConnectionStart;
```

Example using a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md), which notifies of new `resource` performance entries as they are recorded in the browser's performance timeline. Use the `buffered` option to access entries from before the observer creation.

```js
const observer = new PerformanceObserver((list) => {
  list.getEntries().forEach((entry) => {
    const tls = entry.requestStart - entry.secureConnectionStart;
    if (tls > 0) {
      console.log(`${entry.name}: TLS negotiation duration: ${tls}ms`);
    }
  });
});

observer.observe({ type: "resource", buffered: true });
```

Example using [Performance.getEntriesByType()](Web-API-Performance-getEntriesByType--efaadc9085.md), which only shows `resource` performance entries present in the browser's performance timeline at the time you call this method:

```js
const resources = performance.getEntriesByType("resource");
resources.forEach((entry) => {
  const tls = entry.requestStart - entry.secureConnectionStart;
  if (tls > 0) {
    console.log(`${entry.name}: TLS negotiation duration: ${tls}ms`);
  }
});
```

### Cross-origin timing information

If the value of the `secureConnectionStart` property is `0`, the resource is either not using a secure connection or it is a cross-origin request. To allow seeing cross-origin timing information, the [Timing-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Timing-Allow-Origin) HTTP response header needs to be set.

For example, to allow `https://developer.mozilla.org` to see timing resources, the cross-origin resource should send:

```http
Timing-Allow-Origin: https://developer.mozilla.org
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/secureConnectionStart)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/secureConnectionStart)

## See also

- [Timing-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Timing-Allow-Origin)
