---
title: MDN — Broadcast Channel API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Broadcast_Channel_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2f0e1807f6a5a06586d223a2afe6ce9c84b4b096ed9329944349669d7db92f5f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 468
---

# MDN — Broadcast Channel API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [BroadcastChannel](Web-API-BroadcastChannel--d8b5b393dd.md) · [BroadcastChannel: postMessage() method](Web-API-BroadcastChannel-postMessage--5b6990cbf4.md) · [The structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md) · [State Partitioning](../web-privacy/Web-Privacy-Guides-State_Partitioning--0a27eccc67.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Broadcast_Channel_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/broadcast_channel_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/broadcast_channel_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.BroadcastChannel`

## Reference text

[MDN DefaultAPISidebar — Broadcast Channel API](https://developer.mozilla.org/en-US/docs/Web/API/Broadcast_Channel_API) *[worker availability: see upstream page]*

The **Broadcast Channel API** allows basic communication between [browsing contexts](https://developer.mozilla.org/en-US/docs/Glossary/browsing%20context) (that is, _windows_, _tabs_, _frames_, or _iframes_) and workers on the same [origin](../glossary/Glossary-Origin--63ebd9f4a6.md).

> [!NOTE]
> To be exact, communication is allowed between browsing contexts using the same [storage partition](../web-privacy/Web-Privacy-Guides-State_Partitioning--0a27eccc67.md). Storage is first partitioned according to top-level sites—so for example, if you have one opened page at `a.com` that embeds an iframe from `b.com`, and another page opened to `b.com`, then the iframe cannot communicate with the second page despite them being technically same-origin. However, if the first page is also on `b.com`, then the iframe can communicate with the second page.

By creating a [BroadcastChannel](Web-API-BroadcastChannel--d8b5b393dd.md) object, you can receive any messages that are posted to it. You don't have to maintain a reference to the frames or workers you wish to communicate with: they can "subscribe" to a particular channel by constructing their own [BroadcastChannel](Web-API-BroadcastChannel--d8b5b393dd.md) with the same name, and have bi-directional communication between all of them.

[Source image: The principle of the Broadcast Channel API](https://developer.mozilla.org/en-US/docs/Web/API/Broadcast_Channel_API/broadcastchannel.png)

## Broadcast Channel interface

### Creating or joining a channel

A client joins a broadcast channel by creating a [BroadcastChannel](Web-API-BroadcastChannel--d8b5b393dd.md) object. Its [constructor](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel/BroadcastChannel) takes one single parameter: the _name_ of the channel. If it is the first to connect to that broadcast channel name, the underlying channel is created.

```js
// Connection to a broadcast channel
const bc = new BroadcastChannel("test_channel");
```

### Sending a message

It is enough to call the [postMessage()](Web-API-BroadcastChannel-postMessage--5b6990cbf4.md) method on the created `BroadcastChannel` object, which takes any object as an argument. An example string message:

```js
// Example of sending of a very simple message
bc.postMessage("This is a test message.");
```

Data sent to the channel is serialized using the [structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md). That means you can send a broad variety of data objects safely without having to serialize them yourself.

The API doesn't associate any semantics to messages, so it is up to the code to know what kind of messages to expect and what to do with them.

### Receiving a message

When a message is posted, a [`message`](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel/message_event) event is dispatched to each [BroadcastChannel](Web-API-BroadcastChannel--d8b5b393dd.md) object connected to this channel. A function can be run for this event using the [onmessage](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel/message_event) event handler:

```js
// A handler that only logs the event to the console:
bc.onmessage = (event) => {
  console.log(event);
};
```

### Disconnecting a channel

To leave a channel, call the [close()](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel/close) method on the object. This disconnects the object from the underlying channel, allowing garbage collection.

```js
// Disconnect the channel
bc.close();
```

## Conclusion

The Broadcast Channel API's self-contained interface allows cross-context communication. It can be used to detect user actions in other tabs within a same origin, like when the user logs in or out.

The messaging protocol is not defined and the different browsing contexts need to implement it themselves; there is no negotiation nor requirement from the specification.

## Interfaces

- [BroadcastChannel](Web-API-BroadcastChannel--d8b5b393dd.md)
  - : Represents a named channel that any [browsing context](https://developer.mozilla.org/en-US/docs/Glossary/browsing%20context) of a given [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) can subscribe to.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Broadcast_Channel_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Broadcast_Channel_API)

## See also

- [BroadcastChannel](Web-API-BroadcastChannel--d8b5b393dd.md), the interface implementing it.
