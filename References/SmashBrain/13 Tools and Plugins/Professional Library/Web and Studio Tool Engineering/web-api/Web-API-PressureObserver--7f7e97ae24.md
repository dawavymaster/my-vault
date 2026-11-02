---
title: MDN — PressureObserver
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PressureObserver
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d295cd164c4b24c5b0fa236730779ea3068202584d0e24a157d5a1d53024ce30
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 150
upstream_status:
- experimental
---

# MDN — PressureObserver

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Compute Pressure API](Web-API-Compute_Pressure_API--82ba215e4f.md) · [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) · [MutationObserver: MutationObserver() constructor](Web-API-MutationObserver-MutationObserver--1c627cbe96.md) · [PerformanceObserver: PerformanceObserver() constructor](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) · [PressureObserver: PressureObserver() constructor](Web-API-PressureObserver-PressureObserver--b366097d8c.md) · [PressureObserver: observe() method](Web-API-PressureObserver-observe--003a022ae5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PressureObserver) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pressureobserver/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pressureobserver/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PressureObserver`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PressureObserver)*[worker availability: see upstream page]**[secure context required]*

The **`PressureObserver`** interface is part of the [Compute Pressure API](Web-API-Compute_Pressure_API--82ba215e4f.md) and is used to observe the pressure changes of system resources such as the CPU.

## Constructor

- [PressureObserver()](Web-API-PressureObserver-PressureObserver--b366097d8c.md) *[experimental]*
  - : Creates and returns a new `PressureObserver` object.

## Static properties

- [PressureObserver.knownSources](https://developer.mozilla.org/en-US/docs/Web/API/PressureObserver/knownSources_static) *[read-only]* *[experimental]*
  - : Returns an array of [source](https://developer.mozilla.org/en-US/docs/Web/API/PressureRecord/source) values supported by the user agent.

## Instance methods

- [PressureObserver.observe()](Web-API-PressureObserver-observe--003a022ae5.md) *[experimental]*
  - : Invokes the pressure observer's callback function when a pressure record for the specified `source` is observed.
- [PressureObserver.unobserve()](https://developer.mozilla.org/en-US/docs/Web/API/PressureObserver/unobserve) *[experimental]*
  - : Stops the pressure observer callback from receiving pressure records from the specified `source`.
- [PressureObserver.disconnect()](https://developer.mozilla.org/en-US/docs/Web/API/PressureObserver/disconnect) *[experimental]*
  - : Stops the pressure observer callback from receiving pressure records from all sources.
- [PressureObserver.takeRecords()](https://developer.mozilla.org/en-US/docs/Web/API/PressureObserver/takeRecords) *[experimental]*
  - : Returns the current list of pressure records stored in the pressure observer, emptying it out.

## Examples

### Log current pressure

This example creates a `PressureObserver` and takes action whenever there is a pressure change. The sample interval is set to 1000ms, meaning that there will be updates at most every second.

```js
function callback(records) {
  const lastRecord = records[records.length - 1];
  console.log(`Current pressure ${lastRecord.state}`);
  if (lastRecord.state === "critical") {
    // disable video feeds
  } else if (lastRecord.state === "serious") {
    // disable video filter effects
  } else {
    // enable all video feeds and filter effects
  }
}

try {
  const observer = new PressureObserver(callback);
  await observer.observe("cpu", {
    sampleInterval: 1000, // 1000ms
  });
} catch (error) {
  // report error setting up the observer
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PressureObserver)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PressureObserver)

## See also

- [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md)
- [MutationObserver](Web-API-MutationObserver-MutationObserver--1c627cbe96.md)
- [ResizeObserver](Web-API-ResizeObserver--bbfb4d5ba3.md)
- [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md)
