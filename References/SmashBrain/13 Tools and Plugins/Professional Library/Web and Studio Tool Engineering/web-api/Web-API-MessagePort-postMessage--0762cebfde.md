---
title: 'MDN — MessagePort: postMessage() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MessagePort/postMessage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7f94b08e382fff98a8cce73273e1b42c469af11be0b4565ff088a1fdc1943a5c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 311
---

# MDN — MessagePort: postMessage() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using channel messaging](Web-API-Channel_Messaging_API-Using_channel_messaging--7200b9b5e7.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MessageChannel: port2 property](Web-API-MessageChannel-port2--f4225835c8.md) · [MessagePort](Web-API-MessagePort--5fbb540541.md) · [Transferable objects](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) · [Window: postMessage() method](Web-API-Window-postMessage--9e3b12bb0e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MessagePort/postMessage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/messageport/postmessage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/messageport/postmessage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.MessagePort.postMessage`

## Reference text

*[worker availability: see upstream page]*

The **`postMessage()`** method of the
[MessagePort](Web-API-MessagePort--5fbb540541.md) interface sends a message from the port, and optionally,
transfers ownership of objects to other browsing contexts.

## Syntax

```js-nolint
postMessage(message)
postMessage(message, transfer)
postMessage(message, options)
```

### Parameters

- `message`
  - : The message you want to send through the channel. This can be of any basic data type. Multiple data items can be sent as an array.

    > [!NOTE]
    > Execution contexts that can message each other may not be in the same [agent cluster](../web-javascript/Web-JavaScript-Reference-Execution_model--63ab8b6c73.md), and therefore cannot share memory. [SharedArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md) objects, or buffer views backed by one, cannot be posted across agent clusters. Trying to do so will generate a [messageerror](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel/messageerror_event) event containing a `DataCloneError` [DOMException](Web-API-DOMException--e2b088cb9e.md) on the receiving end.

- `transfer` *[optional]*
  - : An optional [array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of [transferable objects](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) to transfer ownership of. The ownership of these objects is given to the destination side and they are no longer usable on the sending side. These transferable objects are not automatically sent; they must either be contained in the message or be accessible to the recipient via other means, such as [MessagePort](Web-API-MessagePort--5fbb540541.md) via [MessageEvent.ports](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/ports).
- `options` *[optional]*
  - : An optional object containing the following properties:
    - `transfer` *[optional]*
      - : Has the same meaning as the `transfer` parameter.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

In the following code block, you can see a new channel being created using the
[MessageChannel()](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel/MessageChannel) constructor. When the
IFrame has loaded, we pass [MessageChannel.port2](Web-API-MessageChannel-port2--f4225835c8.md) to the IFrame using
[window.postMessage](Web-API-Window-postMessage--9e3b12bb0e.md) along with a message. The iframe receives the message,
and sends a message back on the `MessageChannel` using `postMessage()`.
The `handleMessage` handler then responds to a message being sent back from the iframe using
`onmessage`, putting it into a paragraph —
[MessageChannel.port1](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel/port1) is listened to, to check when the message arrives.

```js
const channel = new MessageChannel();
const para = document.querySelector("p");

const ifr = document.querySelector("iframe");
const otherWindow = ifr.contentWindow;

ifr.addEventListener("load", iframeLoaded);

function iframeLoaded() {
  otherWindow.postMessage("Transferring message port", "*", [channel.port2]);
}

channel.port1.onmessage = handleMessage;
function handleMessage(e) {
  para.innerHTML = e.data;
}

// in the iframe…

window.addEventListener("message", (event) => {
  const messagePort = event.ports?.[0];
  messagePort.postMessage("Hello from the iframe!");
});
```

For a full working example, see our [channel messaging basic demo](https://github.com/mdn/dom-examples/tree/main/channel-messaging-basic) on GitHub ([run it live too](https://mdn.github.io/dom-examples/channel-messaging-basic/)).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MessagePort/postMessage)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MessagePort/postMessage)

## See also

- [Using channel messaging](Web-API-Channel_Messaging_API-Using_channel_messaging--7200b9b5e7.md)
