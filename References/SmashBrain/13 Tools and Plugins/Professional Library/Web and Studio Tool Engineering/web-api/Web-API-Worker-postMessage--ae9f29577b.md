---
title: 'MDN — Worker: postMessage() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Worker/postMessage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9094fa0b8e70264408f4c989d9dc9392907cc9a3e9b409d793c1aedad4d29fbf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 401
---

# MDN — Worker: postMessage() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DedicatedWorkerGlobalScope: message event](Web-API-DedicatedWorkerGlobalScope-message_event--6ef49b7a2b.md) · [DedicatedWorkerGlobalScope: postMessage() method](Web-API-DedicatedWorkerGlobalScope-postMessage--3280c83f24.md) · [HTMLElement: change event](Web-API-HTMLElement-change_event--3e16bb6ca6.md) · [MessagePort](Web-API-MessagePort--5fbb540541.md) · [MessagePort: postMessage() method](Web-API-MessagePort-postMessage--0762cebfde.md) · [The structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Worker/postMessage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/worker/postmessage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/worker/postmessage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Worker.postMessage`

## Reference text

*[worker availability: see upstream page]*

The **`postMessage()`** method of the [Worker](Web-API-Worker--631c914a06.md) interface sends a message to the worker. The first parameter is the data to send to the worker. The data may be any JavaScript object that can be handled by the [structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md).

The [Worker](Web-API-Worker--631c914a06.md) `postMessage()` method delegates to the [MessagePort](Web-API-MessagePort--5fbb540541.md) [postMessage()](Web-API-MessagePort-postMessage--0762cebfde.md) method, which adds a task on the event loop corresponding to the receiving [MessagePort](Web-API-MessagePort--5fbb540541.md).

The `Worker` can send back information to the thread that spawned it using the [DedicatedWorkerGlobalScope.postMessage](Web-API-DedicatedWorkerGlobalScope-postMessage--3280c83f24.md) method.

## Syntax

```js-nolint
postMessage(message)
postMessage(message, transfer)
postMessage(message, options)
```

### Parameters

- `message`
  - : The object to deliver to the worker; this will be in the `data` field in the event delivered to the [message](Web-API-DedicatedWorkerGlobalScope-message_event--6ef49b7a2b.md) event. This may be any value or JavaScript object handled by the [structured clone](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md) algorithm, which includes cyclical references.

    The `message` parameter is mandatory. If the data to be passed to the worker is unimportant, `null` or `undefined` must be passed explicitly.

- `transfer` *[optional]*
  - : An optional [array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of [transferable objects](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) to transfer ownership of. The ownership of these objects is given to the destination side and they are no longer usable on the sending side. These transferable objects are not automatically sent; they must either be contained in the message or be accessible to the recipient via other means, such as [MessagePort](Web-API-MessagePort--5fbb540541.md) via [MessageEvent.ports](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/ports).
- `options` *[optional]*
  - : An optional object containing the following properties:
    - `transfer` *[optional]*
      - : Has the same meaning as the `transfer` parameter.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

The following code snippet shows the creation of a [Worker](Web-API-Worker--631c914a06.md) object using the [Worker()](Web-API-Worker-Worker--4ec6c69720.md) constructor. When either of two form inputs (`first` and `second`) have their values changed, [change](Web-API-HTMLElement-change_event--3e16bb6ca6.md) events invoke `postMessage()` to send the value of both inputs to the current worker.

```js
const myWorker = new Worker("worker.js");

[first, second].forEach((input) => {
  input.onchange = () => {
    myWorker.postMessage([first.value, second.value]);
    console.log("Message posted to worker");
  };
});
```

For a full example, see our [simple worker example](https://github.com/mdn/dom-examples/tree/main/web-workers/simple-web-worker) ([run example](https://mdn.github.io/dom-examples/web-workers/simple-web-worker/)).

> [!NOTE]
> `postMessage()` can only send a single object at once. As seen above, if you want to pass multiple values you can send an array.

### Transfer Example

This minimum example has `main` create an `ArrayBuffer` and transfer it to `myWorker`, then has `myWorker` transfer it back to `main`, with the size logged at each step.

#### main.js code

```js
// create worker
const myWorker = new Worker("myWorker.js");

// listen for myWorker to transfer the buffer back to main
myWorker.addEventListener("message", (msg) => {
  console.log("message from worker received in main:", msg);

  const bufTransferredBackFromWorker = msg.data;

  console.log(
    "buf.byteLength in main AFTER transfer back from worker:",
    bufTransferredBackFromWorker.byteLength,
  );
});

// create the buffer
const myBuf = new ArrayBuffer(8);

console.log(
  "buf.byteLength in main BEFORE transfer to worker:",
  myBuf.byteLength,
);

// send myBuf to myWorker and transfer the underlying ArrayBuffer
myWorker.postMessage(myBuf, [myBuf]);

console.log(
  "buf.byteLength in main AFTER transfer to worker:",
  myBuf.byteLength,
);
```

#### myWorker.js code

```js
// listen for main to transfer the buffer to myWorker
self.onmessage = (msg) => {
  console.log("message from main received in worker:", msg);

  const bufTransferredFromMain = msg.data;

  console.log(
    "buf.byteLength in worker BEFORE transfer back to main:",
    bufTransferredFromMain.byteLength,
  );

  // send buf back to main and transfer the underlying ArrayBuffer
  self.postMessage(bufTransferredFromMain, [bufTransferredFromMain]);

  console.log(
    "buf.byteLength in worker AFTER transfer back to main:",
    bufTransferredFromMain.byteLength,
  );
};
```

#### Output logged

```bash
buf.byteLength in main BEFORE transfer to worker:        8                     main.js:19
buf.byteLength in main AFTER transfer to worker:         0                     main.js:27

message from main received in worker:                    MessageEvent { ... }  myWorker.js:3
buf.byteLength in worker BEFORE transfer back to main:   8                     myWorker.js:7
buf.byteLength in worker AFTER transfer back to main:    0                     myWorker.js:15

message from worker received in main:                    MessageEvent { ... }  main.js:6
buf.byteLength in main AFTER transfer back from worker:  8                     main.js:10
```

`byteLength` goes to 0 after the `ArrayBuffer` is transferred. For a more sophisticated full working example of `ArrayBuffer` transfer, see this Firefox demo add-on: [GitHub :: ChromeWorker - demo-transfer-arraybuffer](https://github.com/Noitidart/ChromeWorker/tree/aca57d9cadc4e68af16201bdecbfb6f9a6f9ca6b)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Worker/postMessage)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Worker/postMessage)

## See also

- The [Worker](Web-API-Worker--631c914a06.md) interface it belongs to.
