---
title: MDN — Worker
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Worker
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 30f7340c3e611f4c7709d2b360e681c5859ee39c26b48bdb87ba514b52d9e956
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 376
---

# MDN — Worker

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) · [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Worker) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/worker/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/worker/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Worker`

## Reference text

*[worker availability: see upstream page]*

The **`Worker`** interface of the [Web Workers API](Web-API-Web_Workers_API--375311b38e.md) represents a background task that can be created via script, which can send messages back to its creator.

Creating a worker is done by calling the `Worker("path/to/worker/script")` constructor.

Workers may themselves spawn new workers, as long as those workers are hosted at the same [origin](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md) as the parent page.

Note that not all interfaces and functions are available to web workers. See [Functions and classes available to Web Workers](Web-API-Web_Workers_API-Functions_and_classes_available_to_worker--aac14d9d59.md) for details.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Worker)

## Constructors

- [Worker()](Web-API-Worker-Worker--4ec6c69720.md)
  - : Creates a dedicated web worker that executes the script at the specified URL. This also works for [Blob URLs](Web-API-Blob--ebae84163e.md).

## Instance properties

_Inherits properties from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

## Instance methods

_Inherits methods from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [Worker.postMessage()](Web-API-Worker-postMessage--ae9f29577b.md)
  - : Sends a message — consisting of any JavaScript object — to the worker's inner scope.
- [Worker.terminate()](https://developer.mozilla.org/en-US/docs/Web/API/Worker/terminate)
  - : Immediately terminates the worker. This does not let worker finish its operations; it is halted at once. [`ServiceWorker`](Web-API-ServiceWorker--f41532192a.md) instances do not support this method.

## Events

- [`error`](https://developer.mozilla.org/en-US/docs/Web/API/Worker/error_event)
  - : Fires when an error occurs in the worker.
- [`message`](https://developer.mozilla.org/en-US/docs/Web/API/Worker/message_event)
  - : Fires when the worker's parent receives a message from that worker.
- [`messageerror`](https://developer.mozilla.org/en-US/docs/Web/API/Worker/messageerror_event)
  - : Fires when a `Worker` object receives a message that can't be [deserialized](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md).

## Example

The following code snippet creates a `Worker` object using the [Worker()](Web-API-Worker-Worker--4ec6c69720.md) constructor, then uses the worker object:

```js
const myWorker = new Worker("/worker.js");
const first = document.querySelector("input#number1");
const second = document.querySelector("input#number2");

first.onchange = () => {
  myWorker.postMessage([first.value, second.value]);
  console.log("Message posted to worker");
};
```

For a full example, see our [Basic dedicated worker example](https://github.com/mdn/dom-examples/tree/main/web-workers/simple-web-worker) ([run dedicated worker](https://mdn.github.io/dom-examples/web-workers/simple-web-worker/)).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Worker)

## Browser compatibility

Support varies for different types of workers. See each worker type's page for specifics.

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Worker)

### Cross-origin worker error behavior

In early versions of the spec, loading a cross-origin worker script threw a `SecurityError`. Nowadays, an [error](https://developer.mozilla.org/en-US/docs/Web/API/Worker/error_event) event is thrown instead.

## See also

- [Using Web Workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)
- [Functions and classes available to Web Workers](Web-API-Web_Workers_API-Functions_and_classes_available_to_worker--aac14d9d59.md)
- Other kind of workers: [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md) and [Service Worker](Web-API-Service_Worker_API--dd1581f80f.md).
- [`OffscreenCanvas`](Web-API-OffscreenCanvas--892de2c177.md) interface
