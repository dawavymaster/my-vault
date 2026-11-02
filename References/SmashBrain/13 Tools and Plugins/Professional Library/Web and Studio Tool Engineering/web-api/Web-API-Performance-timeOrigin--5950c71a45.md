---
title: 'MDN — Performance: timeOrigin property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Performance/timeOrigin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9cff12af382bd9eca830281b23385dc87c36e90179ce53ecef3d9a53c12404ae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 422
---

# MDN — Performance: timeOrigin property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Performance](Web-API-Performance--756d1d4876.md) · [Performance: now() method](Web-API-Performance-now--d52a9670c0.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) · [Window](Web-API-Window--0813be973f.md) · [Worker](Web-API-Worker--631c914a06.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Performance/timeOrigin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance/timeorigin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performance/timeorigin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Performance.timeOrigin`

## Reference text

*[worker availability: see upstream page]*

The **`timeOrigin`** read-only property of the [Performance](Web-API-Performance--756d1d4876.md) interface returns the high resolution timestamp that is used as the baseline for performance-related timestamps.

In Window contexts, this value represents the time when navigation has started. In [Worker](Web-API-Worker--631c914a06.md) and [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) contexts, this value represents the time when the worker is run. You can use this property to synchronize the time origins between the contexts (see example below).

> [!NOTE]
> The value of `performance.timeOrigin` may differ from the value returned by [Date.now()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md) executed at the time origin, because `Date.now()` may have been impacted by system and user clock adjustments, clock skew, etc. The `timeOrigin` property is a [monotonic clock](https://w3c.github.io/hr-time/#dfn-monotonic-clock) which current time never decreases and which isn't subject to these adjustments.

## Value

A high resolution timestamp which considered to be the beginning of the current document's lifetime. It's calculated like this:

- If the script's [global object](https://developer.mozilla.org/en-US/docs/Glossary/global%20object) is a [Window](Web-API-Window--0813be973f.md), the time origin is determined as follows:
  - If the current [Document](Web-API-Document--50ea3a2869.md) is the first one loaded in the `Window`, the time origin is the time at which the browser context was created.
  - If during the process of unloading the previous document which was loaded in the window, a confirmation dialog was displayed to let the user confirm whether or not to leave the previous page, the time origin is the time at which the user confirmed that navigating to the new page was acceptable.
  - If neither of the above determines the time origin, then the time origin is the time at which the navigation responsible for creating the window's current `Document` took place.

- If the script's global object is a [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) (that is, the script is running as a web worker), the time origin is the moment at which the worker was created.
- In all other cases, the time origin is undefined.

## Examples

### Synchronizing time between contexts

To account for the different time origins in window and worker contexts, you can translate the timestamps coming from worker scripts with the help of the `timeOrigin` property, so the timings synchronize for the entire application.

> [!WARNING]
> [The monotonic clock may not tick while the operating system sleeps](Web-API-Performance-now--d52a9670c0.md). If a window remains open during system sleep and then spawns a worker, translated timestamps from the two contexts may be offset by the duration of the sleep. There is no way to restore exact synchronization: [Date.now()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md) is subject to clock adjustments, while estimating the offset by exchanging timestamps introduces inaccuracy due to message latency.

In worker.js

```js
self.addEventListener("connect", (event) => {
  const port = event.ports[0];

  port.onmessage = () => {
    const workerTaskStart = performance.now();
    // doSomeWork()
    const workerTaskEnd = performance.now();

    // Convert worker-relative timestamps to absolute timestamps, then send to the window
    port.postMessage({
      startTime: workerTaskStart + performance.timeOrigin,
      endTime: workerTaskEnd + performance.timeOrigin,
    });
  };
});
```

In main.js

```js
const worker = new SharedWorker("worker.js");
worker.port.addEventListener("message", (event) => {
  // Convert absolute timestamps into window-relative timestamps
  const workerTaskStart = event.data.startTime - performance.timeOrigin;
  const workerTaskEnd = event.data.endTime - performance.timeOrigin;

  console.log("Worker task start: ", workerTaskStart);
  console.log("Worker task end: ", workerTaskEnd);
});
worker.port.start();
worker.port.postMessage("start");
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Performance/timeOrigin)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Performance/timeOrigin)
