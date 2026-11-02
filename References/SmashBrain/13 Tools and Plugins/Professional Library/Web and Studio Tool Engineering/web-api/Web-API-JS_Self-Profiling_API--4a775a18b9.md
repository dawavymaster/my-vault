---
title: MDN — JS Self-Profiling API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/JS_Self-Profiling_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f2cfc5e455169c4f175320edc001d8571e3b38c50bb8f266b71815c2a4ff3159
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 337
upstream_status:
- experimental
---

# MDN — JS Self-Profiling API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Profile anatomy and format](Web-API-JS_Self-Profiling_API-Profile_content_and_format--fff7d12780.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/JS_Self-Profiling_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/js_self-profiling_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/js_self-profiling_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.Profiler`
- spec-urls: `https://wicg.github.io/js-self-profiling/`

## Reference text

[MDN DefaultAPISidebar — JS Self-Profiling API](https://developer.mozilla.org/en-US/docs/Web/API/JS_Self-Profiling_API)[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/JS_Self-Profiling_API)

The JS Self-Profiling API enables a website to run a sampling profiler, to understand where it is spending JavaScript execution time.

## Concepts and usage

To start a profile, a website creates a [Profiler](https://developer.mozilla.org/en-US/docs/Web/API/Profiler) instance. As soon as the instance is created, it starts sampling the JavaScript execution context.

To stop collecting samples and retrieve the profile, the website calls [Profiler.stop()](https://developer.mozilla.org/en-US/docs/Web/API/Profiler/stop). This returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves to an object containing the profile data.

For example, the following function creates a profiler, then calls a function `genPrimes()`, then stops the profiler and retrieves the profile data:

```js
async function profileGeneratePrimes() {
  const profiler = new Profiler({ sampleInterval: 10, maxBufferSize: 10000 });

  genPrimes();

  const trace = await profiler.stop();
  console.log(trace);
}
```

The profiler is a _sampling profiler_: this means that it periodically records (or _samples_) the current state of the JavaScript [call stack](https://developer.mozilla.org/en-US/docs/Glossary/call%20stack). The profile consists of the collection of these samples. This enables you to understand where, statistically, the program is spending most of its time.

To understand exactly what a profile contains and how it is formatted, see [Profile anatomy and format](Web-API-JS_Self-Profiling_API-Profile_content_and_format--fff7d12780.md).

### Profiling best practices

Collecting and processing profile data incurs a performance overhead of its own, and developers should be careful to manage this. Practices to minimize performance overhead include:

- Use the [`maxBufferSize`](https://developer.mozilla.org/en-US/docs/Web/API/Profiler/Profiler#maxbuffersize) and [`sampleInterval`](https://developer.mozilla.org/en-US/docs/Web/API/Profiler/Profiler#sampleinterval) options to control how many samples to take and how often to sample.
- Sample for short periods in a sampled manner: for example, trace for 5 seconds out of every 60 seconds.
- Process the samples in a web worker to avoid impacting performance on the main thread.
- Aggregate samples on the client before sending them to a telemetry endpoint.

If the JavaScript in your site is [minified](https://developer.mozilla.org/en-US/docs/Glossary/Minification), you will need to transform the profile data based on a [source map](https://developer.mozilla.org/en-US/docs/Glossary/Source%20map), either on the client or on the server, before the data will be usable.

## Interfaces

- [Profiler](https://developer.mozilla.org/en-US/docs/Web/API/Profiler) *[experimental]*
  - : The `Profiler` interface is used to create profiles.

## Security requirements

To use this API, the document must be served with a [document policy](https://wicg.github.io/document-policy/) that includes the `"js-profiling"` configuration point.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/JS_Self-Profiling_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/JS_Self-Profiling_API)
