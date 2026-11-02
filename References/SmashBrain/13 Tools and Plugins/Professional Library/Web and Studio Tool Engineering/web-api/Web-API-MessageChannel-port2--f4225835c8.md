---
title: 'MDN — MessageChannel: port2 property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel/port2
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5e929ad8dca9850cd3b5942895077ef2149db958172c037f2c377b091bc22fb1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — MessageChannel: port2 property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using channel messaging](Web-API-Channel_Messaging_API-Using_channel_messaging--7200b9b5e7.md) · [MessagePort](Web-API-MessagePort--5fbb540541.md) · [MessagePort: message event](Web-API-MessagePort-message_event--9daffdfb7f.md) · [Window: postMessage() method](Web-API-Window-postMessage--9e3b12bb0e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel/port2) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/messagechannel/port2/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/messagechannel/port2/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MessageChannel.port2`

## Reference text

*[worker availability: see upstream page]*

The **`port2`** read-only property of the
[MessageChannel](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel) interface returns the second port of the message channel —
the port attached to the context at the other end of the channel, which the message is
initially sent to.

## Value

A [MessagePort](Web-API-MessagePort--5fbb540541.md) object representing the second port of the channel, the
port attached to the context at the other end of the channel.

## Examples

In the following code block, you can see a new channel being created using the
[MessageChannel()](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel/MessageChannel) constructor. When the
IFrame has loaded, we pass `port2` to the IFrame using
[Window.postMessage()](Web-API-Window-postMessage--9e3b12bb0e.md) along with a message. The
`handleMessage` handler then responds to a message being sent back from the
IFrame (using [onmessage](Web-API-MessagePort-message_event--9daffdfb7f.md)), putting it into a paragraph.
[port1](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel/port1) is listened to, to check when the message arrives.

```js
const channel = new MessageChannel();
const para = document.querySelector("p");

const ifr = document.querySelector("iframe");
const otherWindow = ifr.contentWindow;

ifr.addEventListener("load", iframeLoaded);

function iframeLoaded() {
  otherWindow.postMessage("Hello from the main page!", "*", [channel.port2]);
}

channel.port1.onmessage = handleMessage;
function handleMessage(e) {
  para.innerHTML = e.data;
}
```

For a full working example, see our [channel messaging basic demo](https://github.com/mdn/dom-examples/tree/main/channel-messaging-basic) on GitHub ([run it live too](https://mdn.github.io/dom-examples/channel-messaging-basic/)).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel/port2)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel/port2)

## See also

- [Using channel messaging](Web-API-Channel_Messaging_API-Using_channel_messaging--7200b9b5e7.md)
