---
title: MDN — Resource timing
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/Resource_timing
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9fed277da21a9a97fee93a944a9bffd8102cdd2ae9662321d76551bec952f006
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 536
---

# MDN — Resource timing

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Performance: clearResourceTimings() method](Web-API-Performance-clearResourceTimings--fb7b05869d.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md) · [PerformanceEntry: startTime property](Web-API-PerformanceEntry-startTime--6d350bb58f.md) · [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/Resource_timing) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance_api/resource_timing/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance_api/resource_timing/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`

## Reference text

[MDN DefaultAPISidebar — Performance API](https://developer.mozilla.org/en-US/docs/Web/API/Performance_API/Resource_timing)

Resource Timing is part of the Performance API and enables retrieving and analyzing detailed network timing data for the loading of an application's resources. An application can use the timing metrics to determine, for example, the length of time it takes to load a specific resource (such as an image or a script) either implicitly as part of page load or explicitly from JavaScript, for example using the [fetch()](Web-API-Window-fetch--920006feb5.md) API.

Every resource on a document will be represented by a [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md) entry (extending the [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) interface) with the [entryType](Web-API-PerformanceEntry-entryType--775e676772.md) of `"resource"`.

For each `PerformanceResourceTiming` entry, a _resource loading timeline_ will be recorded, with [high-resolution timestamps](Web-API-DOMHighResTimeStamp--f5e466eace.md) for network events such as redirect start and end times, DNS lookup start and end times, request start, response start and end times, and so on. Besides the timestamps, other properties that provide information about the resource are included as well, such the size of the fetched resource, or the type of resource that initiated the fetch.

See [Typical resource timing metrics](Web-API-PerformanceResourceTiming--638db8f563.md) in the reference page for the [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md) interface.

## Resource loading timestamps

[Source image: Timestamp diagram listing timestamps in the order in which they are recorded for the fetching of a resource](https://mdn.github.io/shared-assets/images/diagrams/api/performance/resource-timing/timestamp-diagram.svg)
Figure 1. Resource loading timestamps ([source](https://w3c.github.io/resource-timing/#attribute-descriptions)).

An application can get timestamps for the various stages used to load a resource. For example the [startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md), DNS timestamps, connection set up times and then various resource download times.

See [timestamps](Web-API-PerformanceResourceTiming--638db8f563.md) in the reference page for the [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md) interface.

## Resource size

The [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md) interface has three properties that can be used to obtain size data about a resource. The [transferSize](Web-API-PerformanceResourceTiming-transferSize--f2f61d8004.md) property returns the size (in bytes) of the fetched resource including the response header fields plus the response payload body.

The [encodedBodySize](Web-API-PerformanceResourceTiming-encodedBodySize--45baf4bdf4.md) property returns the size (in octets) received from the fetch (HTTP or cache), of the _payload body_, **before** removing any applied content-codings. [decodedBodySize](Web-API-PerformanceResourceTiming-decodedBodySize--2707dc0576.md) returns the size (in octets) received from the fetch (HTTP or cache) of the _message body_, **after** removing any applied content-codings.

## Other properties

The [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md) interface provides [additional resources information](Web-API-PerformanceResourceTiming--638db8f563.md). Consult the reference docs for the full list of properties.

## Managing resource buffer sizes

If your website or application fetches more than 250 resources and you want to record more than 250 [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md) entries, you need to increase the size of the resource timing buffer.

To set the size of the browser's performance resource data buffer, use the [Performance.setResourceTimingBufferSize()](https://developer.mozilla.org/en-US/docs/Web/API/Performance/setResourceTimingBufferSize) method, and to clear the browser's performance resource data buffer, use the [Performance.clearResourceTimings()](Web-API-Performance-clearResourceTimings--fb7b05869d.md) method.

To get notified when the browser's resource timing buffer is full, listen for the [resourcetimingbufferfull](https://developer.mozilla.org/en-US/docs/Web/API/Performance/resourcetimingbufferfull_event) event.

The following call allows 500 `"resource"` performance entries in the browser's performance timeline.

```js
performance.setResourceTimingBufferSize(500);
```

For more information, see also [Managing buffer sizes](Web-API-Performance_API-Performance_data--afdf77d25b.md).

## Cross-origin timing information

Many of the resource timing properties are restricted to return `0` or an empty string when the resource is a cross-origin request. To expose cross-origin timing information, the [Timing-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Timing-Allow-Origin) HTTP response header needs to be set.

For more information on the fields affected, see [Cross-origin timing information](Web-API-PerformanceResourceTiming--638db8f563.md) in the reference page for the [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md) interface.

## See also

- [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md)
- [Timing-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Timing-Allow-Origin)
- [Performance.setResourceTimingBufferSize()](https://developer.mozilla.org/en-US/docs/Web/API/Performance/setResourceTimingBufferSize)
- [Performance.clearResourceTimings()](Web-API-Performance-clearResourceTimings--fb7b05869d.md)
