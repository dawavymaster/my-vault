---
title: MDN — BroadcastChannel
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8876ce502feeebb82a5e6d5db23711734d1593a6aad41e3adaf568a43df716fe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 194
---

# MDN — BroadcastChannel

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [BroadcastChannel: postMessage() method](Web-API-BroadcastChannel-postMessage--5b6990cbf4.md) · [Broadcast Channel API](Web-API-Broadcast_Channel_API--ab43ebaba9.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/broadcastchannel/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/broadcastchannel/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.BroadcastChannel`

## Reference text

*[worker availability: see upstream page]*

The **`BroadcastChannel`** interface represents a named channel that any [browsing context](https://developer.mozilla.org/en-US/docs/Glossary/browsing%20context) of a given [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) can subscribe to. It allows communication between different documents (in different windows, tabs, frames or iframes) of the same origin. Messages are broadcasted via a [message](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel/message_event) event fired at all `BroadcastChannel` objects listening to the channel, except the object that sent the message.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel)

## Constructor

- [BroadcastChannel()](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel/BroadcastChannel)
  - : Creates an object linking to the named channel.

## Instance properties

_This interface also inherits properties from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [BroadcastChannel.name](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel/name) *[read-only]*
  - : Returns a string, the name of the channel.

## Instance methods

_This interface also inherits methods from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [BroadcastChannel.postMessage()](Web-API-BroadcastChannel-postMessage--5b6990cbf4.md)
  - : Sends the message, of any type of object, to each `BroadcastChannel` object listening to the same channel.
- [BroadcastChannel.close()](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel/close)
  - : Closes the channel object, indicating it won't get any new messages, and allowing it to be, eventually, garbage collected.

## Events

_This interface also inherits events from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [message](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel/message_event)
  - : Fired when a message arrives on the channel.
    Also available via the `onmessage` property.
- [messageerror](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel/messageerror_event)
  - : Fired when a message arrives that can't be deserialized.
    Also available via the `onmessageerror` property.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BroadcastChannel)

## See also

- Another, more heavyweight, way of communicating between browser contexts: [ServiceWorker](Web-API-ServiceWorker--f41532192a.md).
- [Broadcast Channel API overview](Web-API-Broadcast_Channel_API--ab43ebaba9.md)
