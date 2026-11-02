---
title: MDN — PerformanceResourceTiming
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a636b5b107634bdbda17e7aeba58f6b1542fa3c5196595c72ec103b570f7ea0f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1048
---

# MDN — PerformanceResourceTiming

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [FetchEvent](Web-API-FetchEvent--91be10df86.md) · [Performance: getEntriesByType() method](Web-API-Performance-getEntriesByType--efaadc9085.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceEntry: duration property](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceresourcetiming/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceresourcetiming/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PerformanceResourceTiming`

## Reference text

*[worker availability: see upstream page]*

The **`PerformanceResourceTiming`** interface enables retrieval and analysis of detailed network timing data regarding the loading of an application's resources. An application can use the timing metrics to determine, for example, the length of time it takes to fetch a specific resource, such as an [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md), [SVG element](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md), image, or script.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming)

## Instance properties

### Inherited from `PerformanceEntry`

This interface extends the following [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) properties for resource performance entry types by qualifying and constraining them as follows:

- [PerformanceEntry.duration](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) *[read-only]*
  - : Returns a [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) that is the difference between the [responseEnd](Web-API-PerformanceResourceTiming-responseEnd--65444a6ae0.md) and the [startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) properties.
- [PerformanceEntry.entryType](Web-API-PerformanceEntry-entryType--775e676772.md) *[read-only]*
  - : Returns `"resource"`.
- [PerformanceEntry.name](Web-API-PerformanceEntry-name--186f495e5e.md) *[read-only]*
  - : Returns the resource's URL.
- [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) *[read-only]*
  - : Returns the [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) for the time a resource fetch started. If there are no HTTP redirects or their timing information is not exposed, this value is equivalent to [PerformanceResourceTiming.fetchStart](Web-API-PerformanceResourceTiming-fetchStart--dc1d217c33.md). Otherwise, this value can be earlier than `fetchStart`.

### Timestamps

The interface supports the following timestamp properties which you can see in the diagram and are listed in the order in which they are recorded for the fetching of a resource. An alphabetical listing is shown in the navigation, at left.

[Source image: Timestamp diagram listing timestamps in the order in which they are recorded for the fetching of a resource](https://mdn.github.io/shared-assets/images/diagrams/api/performance/resource-timing/timestamp-diagram.svg)

- [PerformanceResourceTiming.redirectStart](Web-API-PerformanceResourceTiming-redirectStart--ee120f09af.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) that represents the start time of the fetch which initiates the redirect.
- [PerformanceResourceTiming.redirectEnd](Web-API-PerformanceResourceTiming-redirectEnd--714fa75339.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) immediately after receiving the last byte of the response of the last redirect.
- [PerformanceResourceTiming.workerStart](Web-API-PerformanceResourceTiming-workerStart--92dbec68fd.md) *[read-only]*
  - : Returns a [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) immediately before dispatching the [FetchEvent](Web-API-FetchEvent--91be10df86.md) if a Service Worker thread is already running, or immediately before starting the Service Worker thread if it is not already running. If the resource is not intercepted by a Service Worker the property will always return 0.
- [PerformanceResourceTiming.fetchStart](Web-API-PerformanceResourceTiming-fetchStart--dc1d217c33.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) immediately before the browser starts to fetch the resource. If there are no HTTP redirects or their timing information is not exposed, this value is equivalent to [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md). Otherwise, this value can be later than `startTime`.
- [PerformanceResourceTiming.domainLookupStart](Web-API-PerformanceResourceTiming-domainLookupStart--bd36eca947.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) immediately before the browser starts the domain name lookup for the resource.
- [PerformanceResourceTiming.domainLookupEnd](Web-API-PerformanceResourceTiming-domainLookupEnd--7b8e8b30d5.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) representing the time immediately after the browser finishes the domain name lookup for the resource.
- [PerformanceResourceTiming.connectStart](Web-API-PerformanceResourceTiming-connectStart--c846b3de04.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) immediately before the browser starts to establish the connection to the server to retrieve the resource.
- [PerformanceResourceTiming.secureConnectionStart](Web-API-PerformanceResourceTiming-secureConnectionStart--17a6a986d3.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) immediately before the browser starts the handshake process to secure the current connection.
- [PerformanceResourceTiming.connectEnd](Web-API-PerformanceResourceTiming-connectEnd--7eb4eca401.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) immediately after the browser finishes establishing the connection to the server to retrieve the resource.
- [PerformanceResourceTiming.requestStart](Web-API-PerformanceResourceTiming-requestStart--1ba7ebfbca.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) immediately before the browser starts requesting the resource from the server.
- [PerformanceResourceTiming.firstInterimResponseStart](Web-API-PerformanceResourceTiming-firstInterimResponseStart--5809d089e4.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) that represents the interim response time (for example, 100 Continue or 103 Early Hints).
- [PerformanceResourceTiming.responseStart](Web-API-PerformanceResourceTiming-responseStart--4980c8ca18.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) immediately after the browser receives the first byte of the response from the server (which may be an interim response).
- [PerformanceResourceTiming.finalResponseHeadersStart](Web-API-PerformanceResourceTiming-finalResponseHeadersStart--81c2b10482.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) that represents the final headers response time (for example, 200 Success), after any interim response time.
- [PerformanceResourceTiming.responseEnd](Web-API-PerformanceResourceTiming-responseEnd--65444a6ae0.md) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) immediately after the browser receives the last byte of the resource or immediately before the transport connection is closed, whichever comes first.

### Additional resource information

Additionally, this interface exposes the following properties containing more information about a resource:

- [PerformanceResourceTiming.contentType](Web-API-PerformanceResourceTiming-contentType--65347ce2ba.md) *[read-only]*
  - : A string representing a minimized and standardized version of the MIME-type of the fetched resource.
- [PerformanceResourceTiming.contentEncoding](Web-API-PerformanceResourceTiming-contentEncoding--b16cc26af2.md) *[read-only]* *[experimental]*
  - : A string representing the [Content-Encoding](../web-http/Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md) of the fetched resource.
- [PerformanceResourceTiming.decodedBodySize](Web-API-PerformanceResourceTiming-decodedBodySize--2707dc0576.md) *[read-only]*
  - : A number that is the size (in octets) received from the fetch (HTTP or cache) of the message body, after removing any applied content encoding.
- [PerformanceResourceTiming.deliveryType](Web-API-PerformanceResourceTiming-deliveryType--9ca2ae6663.md) *[read-only]*
  - : Indicates how the resource was delivered — for example from the cache or from a navigational prefetch.
- [PerformanceResourceTiming.encodedBodySize](Web-API-PerformanceResourceTiming-encodedBodySize--45baf4bdf4.md) *[read-only]*
  - : A number representing the size (in octets) received from the fetch (HTTP or cache), of the payload body, before removing any applied content encodings.
- [PerformanceResourceTiming.initiatorType](Web-API-PerformanceResourceTiming-initiatorType--5736a040e7.md) *[read-only]*
  - : A string representing the web platform feature that initiated the performance entry.
- [PerformanceResourceTiming.nextHopProtocol](Web-API-PerformanceResourceTiming-nextHopProtocol--1dc8ea7690.md) *[read-only]*
  - : A string representing the network protocol used to fetch the resource, as identified by the [ALPN Protocol ID (RFC7301)](https://datatracker.ietf.org/doc/html/rfc7301).
- [PerformanceResourceTiming.renderBlockingStatus](Web-API-PerformanceResourceTiming-renderBlockingStatus--a0a305a19b.md) *[read-only]*
  - : A string representing the render-blocking status. Either `"blocking"` or `"non-blocking"`.
- [PerformanceResourceTiming.responseStatus](Web-API-PerformanceResourceTiming-responseStatus--fc546a9df5.md) *[read-only]*
  - : A number representing the HTTP response status code returned when fetching the resource.
- [PerformanceResourceTiming.transferSize](Web-API-PerformanceResourceTiming-transferSize--f2f61d8004.md) *[read-only]*
  - : A number representing the size (in octets) of the fetched resource. The size includes the response header fields plus the response payload body.
- [PerformanceResourceTiming.serverTiming](Web-API-PerformanceResourceTiming-serverTiming--8fbd638d19.md) *[read-only]*
  - : An array of [PerformanceServerTiming](Web-API-PerformanceServerTiming--15d684a733.md) entries containing server timing metrics.

## Instance methods

- [PerformanceResourceTiming.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/toJSON)
  - : Returns a JSON-serializable plain object representing the `PerformanceResourceTiming` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Description

The interface's properties create a resource loading timeline with high-resolution timestamps for network events such as redirect start and end times, fetch start, DNS lookup start and end times, response start and end times, and more. Additionally, the interface extends [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) with other properties which provide data about the size of the fetched resource as well as the type of resource that initiated the fetch.

### Typical resource timing metrics

The properties of this interface allow you to calculate certain resource timing metrics. Common use cases include:

- Measuring TCP handshake time (`connectEnd` - `connectStart`)
- Measuring DNS lookup time (`domainLookupEnd` - `domainLookupStart`)
- Measuring redirection time (`redirectEnd` - `redirectStart`)
- Measuring interim request time (`firstInterimResponseStart` - `finalResponseHeadersStart`)
- Measuring request time (`responseStart` - `requestStart`)
- Measuring document request time (`finalResponseHeadersStart` - `requestStart`)
- Measuring TLS negotiation time (`requestStart` - `secureConnectionStart`)
- Measuring time to fetch (without redirects) (`responseEnd` - `fetchStart`)
- Measuring ServiceWorker processing time (`fetchStart` - `workerStart`)
- Checking if content was compressed (`decodedBodySize` should not be `encodedBodySize`)
- Checking if local caches were hit (`transferSize` should be `0`)
- Checking if modern and fast protocols are used (`nextHopProtocol` should be HTTP/2 or HTTP/3)
- Checking if the correct resources are render-blocking (`renderBlockingStatus`)

### Managing resource buffer sizes

By default only 250 resource timing entries are buffered. For more information see the [resource buffer sizes](Web-API-Performance_API-Resource_timing--1b80352855.md) of the Resource Timing guide.

### Cross-origin timing information

Many of the resource timing properties are restricted to return `0` or an empty string when the resource is a cross-origin request. To expose cross-origin timing information, the [Timing-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Timing-Allow-Origin) HTTP response header needs to be set.

The properties which are returned as `0` by default when loading a resource from an origin other than the one of the web page itself: `redirectStart`, `redirectEnd`, `domainLookupStart`, `domainLookupEnd`, `connectStart`, `connectEnd`, `secureConnectionStart`, `requestStart`, and `responseStart`.

For example, to allow `https://developer.mozilla.org` to see resource timing information, the cross-origin resource should send:

```http
Timing-Allow-Origin: https://developer.mozilla.org
```

## Examples

### Logging resource timing information

Example using a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md), which notifies of new `resource` performance entries as they are recorded in the browser's performance timeline. Use the `buffered` option to access entries from before the observer creation.

```js
const observer = new PerformanceObserver((list) => {
  list.getEntries().forEach((entry) => {
    console.log(entry);
  });
});

observer.observe({ type: "resource", buffered: true });
```

Example using [Performance.getEntriesByType()](Web-API-Performance-getEntriesByType--efaadc9085.md), which only shows `resource` performance entries present in the browser's performance timeline at the time you call this method:

```js
const resources = performance.getEntriesByType("resource");
resources.forEach((entry) => {
  console.log(entry);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming)

## See also

- [Resource timing (Overview)](Web-API-Performance_API-Resource_timing--1b80352855.md)
