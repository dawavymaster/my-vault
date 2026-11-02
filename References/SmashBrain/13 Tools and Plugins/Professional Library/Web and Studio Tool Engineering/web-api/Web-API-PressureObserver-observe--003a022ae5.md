---
title: 'MDN — PressureObserver: observe() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PressureObserver/observe
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 12a2430bc58c54883da56eb4226b28f8ebbe8a9e03b8897e15cbc7bd8c973f91
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 199
upstream_status:
- experimental
---

# MDN — PressureObserver: observe() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Compute Pressure API](Web-API-Compute_Pressure_API--82ba215e4f.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [PressureObserver](Web-API-PressureObserver--7f7e97ae24.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Permissions-Policy: compute-pressure directive](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-compute-pressure--a214e2d75d.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PressureObserver/observe) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pressureobserver/observe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pressureobserver/observe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.PressureObserver.observe`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PressureObserver/observe)*[worker availability: see upstream page]**[secure context required]*

The **`observe()`** method of the [PressureObserver](Web-API-PressureObserver--7f7e97ae24.md) interface tells the pressure observer to start observing pressure changes. After this method is called, the observer will call its callback function when a pressure record for the specified `source` is observed.

When a matching [PressureRecord](https://developer.mozilla.org/en-US/docs/Web/API/PressureRecord) is obtained, the pressure observer's callback function is invoked.

## Syntax

```js-nolint
observe(source)
observe(source, options)
```

### Parameters

- `source`
  - : A string specifying which [source](https://developer.mozilla.org/en-US/docs/Web/API/PressureRecord/source) to observe. See [PressureRecord.source](https://developer.mozilla.org/en-US/docs/Web/API/PressureRecord/source) for a list of sources and [PressureObserver.knownSources](https://developer.mozilla.org/en-US/docs/Web/API/PressureObserver/knownSources_static) for a list of sources the user agent supports.
- `options` *[optional]*
  - : An object to configure observation with the following properties:
    - `sampleInterval` *[optional]*
      - : A number representing the requested sampling interval expressed in milliseconds. Defaults to 0 meaning it will get updates as fast as the system can handle it.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

### Exceptions

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [Compute Pressure API](Web-API-Compute_Pressure_API--82ba215e4f.md) is disallowed by a [compute-pressure](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-compute-pressure--a214e2d75d.md) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `source` parameter is not one of the supported sources for this user agent.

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PressureObserver/observe)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PressureObserver/observe)
