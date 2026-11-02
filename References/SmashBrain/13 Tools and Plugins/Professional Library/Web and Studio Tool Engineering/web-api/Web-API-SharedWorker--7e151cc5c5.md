---
title: MDN — SharedWorker
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SharedWorker
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 454cd9af4e276ee38e5721e2da283ac300c63cfe9b1d8451b742fa1b5d2c8661
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 469
---

# MDN — SharedWorker

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [MessagePort](Web-API-MessagePort--5fbb540541.md) · [SharedWorker: SharedWorker() constructor](Web-API-SharedWorker-SharedWorker--4e7c36e918.md) · [SharedWorkerGlobalScope](Web-API-SharedWorkerGlobalScope--cc1de6fd89.md) · [SharedWorkerGlobalScope: connect event](Web-API-SharedWorkerGlobalScope-connect_event--50f677d25b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorker) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sharedworker/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sharedworker/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SharedWorker`

## Reference text

The **`SharedWorker`** interface represents a specific kind of worker that can be _accessed_ from several browsing contexts, such as multiple windows or iframes.
Shared workers implement a different interface than dedicated workers, have a different global scope ([SharedWorkerGlobalScope](Web-API-SharedWorkerGlobalScope--cc1de6fd89.md)), and their constructor is not exposed in [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md), so they cannot be instantiated from dedicated workers.

> [!NOTE]
> If SharedWorker can be accessed from several browsing contexts, all those browsing contexts must share the exact same origin (same protocol, host, and port).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorker)

## Constructors

- [SharedWorker()](Web-API-SharedWorker-SharedWorker--4e7c36e918.md)
  - : Creates a shared web worker that executes the script at the specified URL.

## Instance properties

_Inherits properties from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [SharedWorker.port](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorker/port) *[read-only]*
  - : Returns a [MessagePort](Web-API-MessagePort--5fbb540541.md) object used to communicate with and control the shared worker.

## Events

- [error](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorker/error_event)
  - : Fires when an error occurs in the shared worker.

## Instance methods

_Inherits methods from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

## Example

### Basic usage

In our [Basic shared worker example](https://github.com/mdn/dom-examples/tree/main/web-workers/simple-shared-worker) ([run shared worker](https://mdn.github.io/dom-examples/web-workers/simple-shared-worker/)), we have two HTML pages, each of which uses some JavaScript to perform a simple calculation. The different scripts are using the same worker file to perform the calculation — they can both access it, even if their pages are running inside different windows.

The following code snippet shows creation of a `SharedWorker` object using the [SharedWorker()](Web-API-SharedWorker-SharedWorker--4e7c36e918.md) constructor.
Both scripts contain this:

```js
const myWorker = new SharedWorker("worker.js");
```

> [!NOTE]
> Once a shared worker is created, any script running in the same origin can obtain a reference to that worker and communicate with it.
>
> A shared worker will remain alive as long as any open page holds a reference to it.
> The [`extendedLifetime`](Web-API-SharedWorker-SharedWorker--4e7c36e918.md) constructor option can be set to keep a shared worker alive for a short period after all references are closed.
> This allows the worker to perform any cleanup tasks, such as writing state information to storage, or sending analytics data back to servers.
> For more information, see [Shared worker lifetime](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md) in _Using web workers_.

Both scripts then access the worker through a [MessagePort](Web-API-MessagePort--5fbb540541.md) object created using the [SharedWorker.port](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorker/port) property.
If the `onmessage` event is attached using `addEventListener`, the port is manually started using its `start()` method:

```js
myWorker.port.start();
```

When the port is started, both scripts post messages to the worker and handle messages sent from it using `port.postMessage()` and `port.onmessage`, respectively:

> [!NOTE]
> You can use browser devtools to debug your SharedWorker, by entering a URL in your browser address bar to access the devtools workers inspector; for example, in Chrome, the URL `chrome://inspect/#workers`, and in Firefox, the URL `about:debugging#workers`.

```js
[first, second].forEach((input) => {
  input.onchange = () => {
    myWorker.port.postMessage([first.value, second.value]);
    console.log("Message posted to worker");
  };
});

myWorker.port.onmessage = (e) => {
  result1.textContent = e.data;
  console.log("Message received from worker");
};
```

Inside the worker we use the [onconnect](Web-API-SharedWorkerGlobalScope-connect_event--50f677d25b.md) handler to connect to the same port discussed above. The ports associated with that worker are accessible in the [connect](Web-API-SharedWorkerGlobalScope-connect_event--50f677d25b.md) event's `ports` property — we then use the [MessagePort](Web-API-MessagePort--5fbb540541.md) `start()` method to start the port, and the `onmessage` handler to deal with messages sent from the main threads.

```js
onconnect = (e) => {
  const port = e.ports[0];

  port.addEventListener("message", (e) => {
    const workerResult = `Result: ${e.data[0] * e.data[1]}`;
    port.postMessage(workerResult);
  });

  port.start(); // Required when using addEventListener. Otherwise called implicitly by onmessage setter.
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorker)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorker)

## See also

- [Worker](Web-API-Worker--631c914a06.md)
