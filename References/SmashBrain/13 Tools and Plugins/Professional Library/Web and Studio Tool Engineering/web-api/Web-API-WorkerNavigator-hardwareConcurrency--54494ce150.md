---
title: 'MDN — WorkerNavigator: hardwareConcurrency property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/hardwareConcurrency
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 155038467e1fec2c52ed7abd277d72b92151f96d9eac1ff5bb280e9706bc19d2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 238
---

# MDN — WorkerNavigator: hardwareConcurrency property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Worker](Web-API-Worker--631c914a06.md) · [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md) · [Number](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/hardwareConcurrency) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workernavigator/hardwareconcurrency/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workernavigator/hardwareconcurrency/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.WorkerNavigator.hardwareConcurrency`

## Reference text

*[worker availability: see upstream page]*

The **`navigator.hardwareConcurrency`** read-only property
returns the number of logical processors available to run threads on the user's
computer.

## Value

A [Number](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) indicating the number of logical processor cores.

Modern computers have multiple physical processor cores in their CPU (two or four cores
is typical), but each physical core is also usually able to run more than one thread at
a time using advanced scheduling techniques. So a four-core CPU may offer eight
**logical processor cores**, for example. The number of logical processor
cores can be used to measure the number of threads which can effectively be run at once
without them having to context switch.

The browser may, however, choose to report a lower number of logical cores in order to
represent more accurately the number of [Worker](Web-API-Worker--631c914a06.md)s that can run at once, so
don't treat this as an absolute measurement of the number of cores in the user's system.

## Examples

In this example, one [Worker](Web-API-Worker--631c914a06.md) is created for each logical processor
reported by the browser and a record is created which includes a reference to the new
worker as well as a Boolean value indicating whether or not we're using that worker yet;
these objects are, in turn, stored into an array for later use. This creates a pool of
workers we can use to process requests later.

The following code can be run in a worker:

```js
let workerList = [];

for (let i = 0; i < navigator.hardwareConcurrency; i++) {
  let newWorker = {
    worker: new Worker("cpu-worker.js"),
    inUse: false,
  };
  workerList.push(newWorker);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/hardwareConcurrency)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/hardwareConcurrency)

## See also

- [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md)
