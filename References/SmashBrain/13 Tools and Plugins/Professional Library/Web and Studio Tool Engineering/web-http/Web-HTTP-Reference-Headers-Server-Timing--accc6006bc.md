---
title: MDN — Server-Timing header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Server-Timing
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0f9d1396c71fbd25973404d763e3b3c04d3101b8d33f0320f741b9a7f6d24e52
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 446
---

# MDN — Server-Timing header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PerformanceServerTiming](../web-api/Web-API-PerformanceServerTiming--15d684a733.md) · [Trailer header](Web-HTTP-Reference-Headers-Trailer--d763087653.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Server-Timing) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/server-timing/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/server-timing/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Server-Timing`

## Reference text

The HTTP **`Server-Timing`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) communicates one or more performance metrics about the request-response cycle to the user agent.
It is used to surface backend server timing metrics (for example, database read/write, CPU time, file system access, etc.) in the developer tools in the user's browser or in the [PerformanceServerTiming](../web-api/Web-API-PerformanceServerTiming--15d684a733.md) interface.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
// A single metric
Server-Timing: <timing-metric>

// Multiple metrics as a comma-separated list
Server-Timing: <timing-metric>, …, <timing-metricN>
```

A `<timing-metric>` has a name, and may include an optional duration and an optional description.
For example:

```http
// A metric with a name only
Server-Timing: missedCache

// A metric with a duration
Server-Timing: cpu;dur=2.4

// A metric with a description and duration
Server-Timing: cache;desc="Cache Read";dur=23.2

// Two metrics with duration values
Server-Timing: db;dur=53, app;dur=47.2
```

## Directives

- `<timing-metric>`
  - : A comma-separated list of one or more metrics with the following components separated by semi-colons:
    - `<name>`
      - : A name token (no spaces or special characters) for the metric that is implementation-specific or defined by the server, like `cacheHit`.
    - `<duration>` *[optional]*
      - : A duration as the string `dur`, followed by `=`, followed by a value, like `dur=23.2`.
    - `<description>` *[optional]*
      - : A description as the string `desc`, followed by `=`, followed by a value as a token or a quoted string, like `desc=prod` or `desc="DB lookup"`.

Names and descriptions should be kept as short as possible (for example, use abbreviations and omit optional values) to minimize HTTP data overhead.

## Description

### Privacy and security

The `Server-Timing` header may expose potentially sensitive application and infrastructure information.
Decide which metrics to send, when to send them, and who should see them based on the use case.
For example, you may decide to only show metrics to authenticated users and nothing on public responses.

### PerformanceServerTiming interface

In addition to having `Server-Timing` header metrics appear in the developer tools of the browser, the [PerformanceServerTiming](../web-api/Web-API-PerformanceServerTiming--15d684a733.md) interface enables tools to automatically collect and process metrics from JavaScript. This interface is restricted to the same origin, but you can use the [Timing-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Timing-Allow-Origin) header to specify the domains that are allowed to access the server metrics. The interface is only available in secure contexts (HTTPS) in some browsers.

The components of the `Server-Timing` header map to the [PerformanceServerTiming](../web-api/Web-API-PerformanceServerTiming--15d684a733.md) properties as follows:

- `"name"` -> [PerformanceServerTiming.name](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceServerTiming/name)
- `"dur"` -> [PerformanceServerTiming.duration](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceServerTiming/duration)
- `"desc"` -> [PerformanceServerTiming.description](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceServerTiming/description)

## Examples

### Sending a metric using the Server-Timing header

The following response includes a metric `custom-metric` with a duration of `123.45` milliseconds, and a description of "My custom metric":

```http
Server-Timing: custom-metric;dur=123.45;desc="My custom metric"
```

### Server-Timing as HTTP trailer

In the following response, the [Trailer](Web-HTTP-Reference-Headers-Trailer--d763087653.md) header is used to indicate that a `Server-Timing` header will follow the response body.
A metric `custom-metric` with a duration of `123.4` milliseconds is sent.

```http
HTTP/1.1 200 OK
Transfer-Encoding: chunked
Trailer: Server-Timing

--- response body ---
Server-Timing: custom-metric;dur=123.4
```

> [!WARNING]
> Only the browser's DevTools can use the `Server-Timing` header as an HTTP trailer to display information in the Network -> Timings tab.
> The Fetch API cannot access HTTP trailers.
> See [Browser compatibility](#browser_compatibility) for more information.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Server-Timing)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Server-Timing)

## See also

- [PerformanceServerTiming](../web-api/Web-API-PerformanceServerTiming--15d684a733.md)
- [Trailer](Web-HTTP-Reference-Headers-Trailer--d763087653.md) header
