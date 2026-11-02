---
title: 'MDN — DedicatedWorkerGlobalScope: postMessage() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope/postMessage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3078a58945dec048668802dd9312524c8881987cbd35ae1bea9a4775c7cf94c4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 399
---

# MDN — DedicatedWorkerGlobalScope: postMessage() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) · [MessagePort](Web-API-MessagePort--5fbb540541.md) · [The structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md) · [Transferable objects](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) · [Worker: postMessage() method](Web-API-Worker-postMessage--ae9f29577b.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope/postMessage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dedicatedworkerglobalscope/postmessage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/dedicatedworkerglobalscope/postmessage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DedicatedWorkerGlobalScope.postMessage`

## Reference text

*[worker availability: see upstream page]*

The **`postMessage()`** method of the [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) interface sends a message to the main thread that spawned it.

This accepts a data parameter, which contains data to copy from the worker to the main thread.
The data may be any value or JavaScript object handled by the [structured clone](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md) algorithm, which includes cyclical references.

The method also accepts an optional array of [transferable objects](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) to _transfer_ to the main thread;
Unlike the data parameter transferred objects are no longer usable in the worker thread.
(Where possible, objects are transferred using a high performance zero-copy operation).

The main scope that spawned the worker can send back information to the thread that spawned it using the [Worker.postMessage](Web-API-Worker-postMessage--ae9f29577b.md) method.

## Syntax

```js-nolint
postMessage(message)
postMessage(message, transfer)
postMessage(message, options)
```

### Parameters

- `message`
  - : The object to deliver to the main thread; this will be in the data field in the event delivered to the [message](https://developer.mozilla.org/en-US/docs/Web/API/Window/message_event) event.
    This may be any value or JavaScript object handled by the [structured clone](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md) algorithm, which includes cyclical references.

- `transfer` *[optional]*
  - : An optional [array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of [transferable objects](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) to transfer ownership of. The ownership of these objects is given to the destination side and they are no longer usable on the sending side. These transferable objects are not automatically sent; they must either be contained in the message or be accessible to the recipient via other means, such as [MessagePort](Web-API-MessagePort--5fbb540541.md) via [MessageEvent.ports](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/ports).
- `options` *[optional]*
  - : An optional object containing the following properties:
    - `transfer` *[optional]*
      - : Has the same meaning as the `transfer` parameter.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

The following code snippet shows `worker.js`, in which an `onmessage` handler is used to handle messages from the main script.
Inside the handler a calculation is done from which a result message is created; this is then sent back to the main thread using `postMessage(workerResult);`

```js
onmessage = (e) => {
  console.log("Message received from main script");
  const workerResult = `Result: ${e.data[0] * e.data[1]}`;
  console.log("Posting message back to main script");
  postMessage(workerResult);
};
```

In the main script, `onmessage` would have to be called on a `Worker object`, whereas inside the worker script you just need `onmessage` because the worker is effectively the global scope ([DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md)).

For a full example, see our [Basic dedicated worker example](https://github.com/mdn/dom-examples/tree/main/web-workers/simple-web-worker) ([run dedicated worker](https://mdn.github.io/dom-examples/web-workers/simple-web-worker/)).

> [!NOTE]
> `postMessage()` can only send a single object at once. As seen above, if you want to pass multiple values you can send an array.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope/postMessage)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DedicatedWorkerGlobalScope/postMessage)

## See also

The [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) interface it belongs to.
