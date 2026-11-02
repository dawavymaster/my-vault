---
title: 'MDN — BroadcastChannel: postMessage() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel/postMessage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9ef240a1e1493b1c3d5071b51d498a05eb75f2c710a4bb6b67d440bd3d7ac900
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 178
---

# MDN — BroadcastChannel: postMessage() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [BroadcastChannel](Web-API-BroadcastChannel--d8b5b393dd.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [The structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md) · [JavaScript execution model](../web-javascript/Web-JavaScript-Reference-Execution_model--63ab8b6c73.md) · [Object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel/postMessage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/broadcastchannel/postmessage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/broadcastchannel/postmessage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.BroadcastChannel.postMessage`

## Reference text

*[worker availability: see upstream page]*

The **`postMessage()`** method of the [BroadcastChannel](Web-API-BroadcastChannel--d8b5b393dd.md) interface sends a message,
which can be of any kind of [Object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md),
to each listener in any [browsing context](https://developer.mozilla.org/en-US/docs/Glossary/browsing%20context) with the same [origin](../glossary/Glossary-Origin--63ebd9f4a6.md).
The message is transmitted as a [message](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel/message_event) event
targeted at each [BroadcastChannel](Web-API-BroadcastChannel--d8b5b393dd.md) bound to the channel.

## Syntax

```js-nolint
postMessage(message)
```

### Parameters

- `message`
  - : Data to be sent to the other window. The data is serialized using the [structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md).
    This means you can pass a broad variety of data objects safely to the destination window without having to serialize them yourself.

    > [!NOTE]
    > Execution contexts that can message each other may not be in the same [agent cluster](../web-javascript/Web-JavaScript-Reference-Execution_model--63ab8b6c73.md), and therefore cannot share memory. [SharedArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md) objects, or buffer views backed by one, cannot be posted across agent clusters. Trying to do so will generate a [messageerror](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel/messageerror_event) event containing a `DataCloneError` [DOMException](Web-API-DOMException--e2b088cb9e.md) on the receiving end.

### Return value

None.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [BroadcastChannel](Web-API-BroadcastChannel--d8b5b393dd.md) has already been closed.
- `DataCloneError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if any part of the input data is not serializable.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel/postMessage)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel/postMessage)

## See also

- [BroadcastChannel](Web-API-BroadcastChannel--d8b5b393dd.md), the interface it belongs to.
