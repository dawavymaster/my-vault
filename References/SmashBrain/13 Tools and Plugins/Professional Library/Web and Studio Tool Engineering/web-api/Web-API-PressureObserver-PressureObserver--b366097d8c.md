---
title: 'MDN — PressureObserver: PressureObserver() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PressureObserver/PressureObserver
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 71011d92472287075ba20fa542a23dad4c51aea9f2d9fa3832ed45091eaceb0a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 164
upstream_status:
- experimental
---

# MDN — PressureObserver: PressureObserver() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Compute Pressure API](Web-API-Compute_Pressure_API--82ba215e4f.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [PressureObserver](Web-API-PressureObserver--7f7e97ae24.md) · [PressureObserver: observe() method](Web-API-PressureObserver-observe--003a022ae5.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Permissions-Policy: compute-pressure directive](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-compute-pressure--a214e2d75d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PressureObserver/PressureObserver) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pressureobserver/pressureobserver/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pressureobserver/pressureobserver/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.PressureObserver.PressureObserver`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PressureObserver/PressureObserver)*[worker availability: see upstream page]**[secure context required]*

The **`PressureObserver()`** constructor creates a new [PressureObserver](Web-API-PressureObserver--7f7e97ae24.md) object to watch for changes to pressure changes of system resources such as the CPU.

## Syntax

```js-nolint
new PressureObserver(callback)
```

### Parameters

- `callback`
  - : A callback that will be invoked when pressure records are observed. When the callback is invoked, the following parameters are available:
    - `changes`
      - : An array containing all [PressureRecord](https://developer.mozilla.org/en-US/docs/Web/API/PressureRecord) objects recorded since the last time the callback was called, or the last time the observer's [takeRecords()](https://developer.mozilla.org/en-US/docs/Web/API/PressureObserver/takeRecords) method was called.
    - `observer`
      - : The [observer](Web-API-PressureObserver--7f7e97ae24.md) object that is receiving the above records.

### Return value

A new [PressureObserver](Web-API-PressureObserver--7f7e97ae24.md) object with the specified `callback` function that will be invoked when [PressureObserver.observe()](Web-API-PressureObserver-observe--003a022ae5.md) was called to watch pressure changes.

### Exceptions

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [Compute Pressure API](Web-API-Compute_Pressure_API--82ba215e4f.md) is disallowed by a [compute-pressure](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-compute-pressure--a214e2d75d.md) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).

## Examples

### Log current pressure

This example creates a [PressureObserver](Web-API-PressureObserver--7f7e97ae24.md) and takes action whenever there is a pressure change. The sample interval is set to 1000ms, meaning that there will be updates at most every second.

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PressureObserver/PressureObserver)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PressureObserver/PressureObserver)
