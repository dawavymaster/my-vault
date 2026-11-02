---
title: 'MDN — SharedWorkerGlobalScope: connect event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SharedWorkerGlobalScope/connect_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7660b34e34c6f200d8e07b93c7525d36193cbe04fb1c3bd663dae841fa948fbb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 165
---

# MDN — SharedWorkerGlobalScope: connect event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [MessageEvent](Web-API-MessageEvent--5a85075934.md) · [MessagePort](Web-API-MessagePort--5fbb540541.md) · [SharedWorkerGlobalScope](Web-API-SharedWorkerGlobalScope--cc1de6fd89.md) · [Using Web Workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorkerGlobalScope/connect_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sharedworkerglobalscope/connect_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sharedworkerglobalscope/connect_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.SharedWorkerGlobalScope.connect_event`

## Reference text

The **`connect`** event is fired in shared workers at their [SharedWorkerGlobalScope](Web-API-SharedWorkerGlobalScope--cc1de6fd89.md) when a new client connects.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("connect", (event) => { })

onconnect = (event) => { }
```

## Event type

A [MessageEvent](Web-API-MessageEvent--5a85075934.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorkerGlobalScope/connect_event)

## Examples

This example shows a shared worker file — when a connection to the worker occurs from a main thread via a [MessagePort](Web-API-MessagePort--5fbb540541.md), the `onconnect` event handler fires. The event object is a [MessageEvent](Web-API-MessageEvent--5a85075934.md).

The connecting port can be referenced through the event object's `ports` parameter; this reference can have an `onmessage` handler attached to it to handle messages coming in through the port, and its `postMessage()` method can be used to send messages back to the main thread using the worker.

```js
self.onconnect = (e) => {
  const port = e.ports[0];

  port.onmessage = (e) => {
    const workerResult = `Result: ${e.data[0] * e.data[1]}`;
    port.postMessage(workerResult);
  };

  port.start();
};
```

For a complete running example, see our [Basic shared worker example](https://github.com/mdn/dom-examples/tree/main/web-workers/simple-shared-worker) ([run shared worker](https://mdn.github.io/dom-examples/web-workers/simple-shared-worker/).)

### addEventListener equivalent

You could also set up an event handler using the [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) method:

```js
self.addEventListener("connect", (e) => {
  const port = e.ports[0];

  port.onmessage = (e) => {
    const workerResult = `Result: ${e.data[0] * e.data[1]}`;
    port.postMessage(workerResult);
  };
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorkerGlobalScope/connect_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SharedWorkerGlobalScope/connect_event)

## See also

- [Using web workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)
- [SharedWorkerGlobalScope](Web-API-SharedWorkerGlobalScope--cc1de6fd89.md)
