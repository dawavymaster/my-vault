---
title: MDN — Using channel messaging
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Channel_Messaging_API/Using_channel_messaging
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ba9822b08c89507b11cf95bd7a94c08eb8cd1d2d336e4dc4e62a829d3a184194
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 789
---

# MDN — Using channel messaging

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Broadcast Channel API](Web-API-Broadcast_Channel_API--ab43ebaba9.md) · [Channel Messaging API](Web-API-Channel_Messaging_API--46f7d13a68.md) · [MessageChannel: port2 property](Web-API-MessageChannel-port2--f4225835c8.md) · [MessagePort: postMessage() method](Web-API-MessagePort-postMessage--0762cebfde.md) · [Node: textContent property](Web-API-Node-textContent--bc984df7ef.md) · [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Channel_Messaging_API/Using_channel_messaging) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/channel_messaging_api/using_channel_messaging/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/channel_messaging_api/using_channel_messaging/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- browser-compat: `['api.MessageChannel', 'api.MessagePort']`

## Reference text

[MDN DefaultAPISidebar — Channel Messaging API](https://developer.mozilla.org/en-US/docs/Web/API/Channel_Messaging_API/Using_channel_messaging) *[worker availability: see upstream page]*

The [Channel Messaging API](Web-API-Channel_Messaging_API--46f7d13a68.md) allows two separate scripts running in different browsing contexts attached to the same document (e.g., two [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) elements, the main document and a single [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), or two documents via a [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md)) to communicate directly, passing messages between each other through two-way channels (or pipes) with a port at each end.

In this article we'll explore the basics of using this technology.

## Use cases

Channel messaging is mainly useful in cases where you've got a social site that embeds capabilities from other sites into its main interface via iframes, such as games, address books or an audio player with personalized music choices. When these act as standalone units, things are OK, but the difficulty comes when you want interaction between the main site and the [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) elements, or between different [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) elements. For example, what if you wanted to add a contact to the address book from the main site, add high scores from your game to your main profile, or add new background music choices from the audio player to the game? Such things are not so easy using conventional web technology, because of the security models the web uses. You have to think about whether the origins trust each other, and how the messages are passed.

Message channels on the other hand can provide a secure channel that allows you to pass data between different browsing contexts.

> [!NOTE]
> For more information and ideas, the [Ports as the basis of an object-capability model on the Web](https://html.spec.whatwg.org/multipage/comms.html#ports-as-the-basis-of-an-object-capability-model-on-the-web) section of the spec is a useful read.

## Simple examples

To get you started, we have published a couple of demos on GitHub. First, check our [channel messaging basic demo](https://github.com/mdn/dom-examples/tree/main/channel-messaging-basic) ([run it live too](https://mdn.github.io/dom-examples/channel-messaging-basic/)), which shows a really simple single message transfer between a page and an embedded [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md).

Second, have a look at our [multimessaging demo](https://github.com/mdn/dom-examples/tree/main/channel-messaging-multimessage) ([run this live](https://mdn.github.io/dom-examples/channel-messaging-multimessage/)), which shows a slightly more complex setup that can send multiple messages between the main page and an IFrame.

We'll be focusing on the latter example in this article, which looks like:

[Source image: Demo with "Hello this is my demo" sent as five separate messages. The messages are displayed as a bulleted list.](https://developer.mozilla.org/en-US/docs/Web/API/Channel_Messaging_API/Using_channel_messaging/channel-messaging-demo.png)

## Creating the channel

In the main page of the demo, we have a simple form with a text input for entering messages to be sent to an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md). We also have a paragraph which we will use later on to display confirmation messages that we will receive back from the [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md).

```js
const input = document.getElementById("message-input");
const output = document.getElementById("message-output");
const button = document.querySelector("button");
const iframe = document.querySelector("iframe");

const channel = new MessageChannel();
const port1 = channel.port1;

// Wait for the iframe to load
iframe.addEventListener("load", onLoad);

function onLoad() {
  // Listen for button clicks
  button.addEventListener("click", onClick);

  // Listen for messages on port1
  port1.onmessage = onMessage;

  // Transfer port2 to the iframe
  iframe.contentWindow.postMessage("init", "*", [channel.port2]);
}

// Post a message on port1 when the button is clicked
function onClick(e) {
  e.preventDefault();
  port1.postMessage(input.value);
}

// Handle messages received on port1
function onMessage(e) {
  output.innerHTML = e.data;
  input.value = "";
}
```

We start off by creating a new message channel by using the [MessageChannel()](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel/MessageChannel) constructor.

When the IFrame has loaded, we register an `onclick` handler for our button and an `onmessage` handler for [MessageChannel.port1](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel/port1). Finally we transfer [MessageChannel.port2](Web-API-MessageChannel-port2--f4225835c8.md) to the IFrame using the [window.postMessage](Web-API-Window-postMessage--9e3b12bb0e.md) method.

Let's explore how the `iframe.contentWindow.postMessage` line works in more detail. It takes three arguments:

1. The message being sent. For this initial port transferring this message could be an empty string but in this example it is set to `'init'`.
2. The origin the message is to be sent to. `*` means "any origin".
3. An object, the ownership of which is transferred to the receiving browsing context. In this case, we are transferring [MessageChannel.port2](Web-API-MessageChannel-port2--f4225835c8.md) to the IFrame, so it can be used to communicate with the main page.

When our button is clicked, we prevent the form from submitting as normal and then send the value entered in our text input to the IFrame via the [MessageChannel](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel).

## Receiving the port and message in the IFrame

In the [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) elements, we have the following JavaScript:

```js
const list = document.querySelector("ul");
let port2;

// Listen for the initial port transfer message
window.addEventListener("message", initPort);

// Setup the transferred port
function initPort(e) {
  port2 = e.ports[0];
  port2.onmessage = onMessage;
}

// Handle messages received on port2
function onMessage(e) {
  const listItem = document.createElement("li");
  listItem.textContent = e.data;
  list.appendChild(listItem);
  port2.postMessage(`Message received by IFrame: "${e.data}"`);
}
```

When the initial message is received from the main page via the [window.postMessage](Web-API-Window-postMessage--9e3b12bb0e.md) method, we run the `initPort` function. This saves the transferred port and registers an `onmessage` handler that will be called each time a message is passed through our [MessageChannel](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel).

When a message is received from the main page, we create a list item and insert it in the unordered list, setting the [textContent](Web-API-Node-textContent--bc984df7ef.md) of the list item equal to the event's `data` attribute (this contains the actual message).

Next, we post a confirmation message back to the main page via the message channel by calling [MessagePort.postMessage](Web-API-MessagePort-postMessage--0762cebfde.md) on [MessageChannel.port2](Web-API-MessageChannel-port2--f4225835c8.md) that was initially transferred to the iframe.

## Receiving the confirmation in the main page

Returning to the main page, let's now look at the `onmessage` handler function.

```js
// Handle messages received on port1
function onMessage(e) {
  output.innerHTML = e.data;
  input.value = "";
}
```

When a message is received back from the IFrame confirming that the original message was received successfully, this outputs the confirmation to a paragraph and empties the text input ready for the next message to be sent.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Channel_Messaging_API/Using_channel_messaging)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Channel_Messaging_API/Using_channel_messaging)

## See also

- [Channel Messaging API](Web-API-Channel_Messaging_API--46f7d13a68.md)
- [Web Workers API](Web-API-Web_Workers_API--375311b38e.md)
- [Broadcast Channel API](Web-API-Broadcast_Channel_API--ab43ebaba9.md)
