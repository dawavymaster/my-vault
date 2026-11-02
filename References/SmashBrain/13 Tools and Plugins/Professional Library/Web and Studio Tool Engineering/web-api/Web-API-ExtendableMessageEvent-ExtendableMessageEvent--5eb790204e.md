---
title: 'MDN — ExtendableMessageEvent: ExtendableMessageEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ExtendableMessageEvent/ExtendableMessageEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1878136dda0c1c978c1517bc9804a637cfb9eed2cb9d7caca259460e8d145c0f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 161
---

# MDN — ExtendableMessageEvent: ExtendableMessageEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Channel Messaging API](Web-API-Channel_Messaging_API--46f7d13a68.md) · [ExtendableMessageEvent](Web-API-ExtendableMessageEvent--eb6783cf72.md) · [MessagePort](Web-API-MessagePort--5fbb540541.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) · [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableMessageEvent/ExtendableMessageEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/extendablemessageevent/extendablemessageevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/extendablemessageevent/extendablemessageevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.ExtendableMessageEvent.ExtendableMessageEvent`

## Reference text

*[worker availability: see upstream page]*

The **`ExtendableMessageEvent()`** constructor creates a new [ExtendableMessageEvent](Web-API-ExtendableMessageEvent--eb6783cf72.md) object.

## Syntax

```js-nolint
new ExtendableMessageEvent(type)
new ExtendableMessageEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers set it to `messageerror` or `message`.
- `options` *[optional]*
  - : An object that, _in addition of the properties defined in [ExtendableEvent()](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableEvent/ExtendableEvent)_, can have the following properties:
    - `data` *[optional]*
      - : The event's data; this can be any data type. It defaults to `null`.
    - `origin` *[optional]*
      - : A string that defines the origin of the corresponding service worker's environment settings object.
        It defaults to `""`.
    - `lastEventId` *[optional]*
      - : A string that defines the last event ID of the event source. It defaults to `""`.
    - `source` *[optional]*
      - : The [Client](https://developer.mozilla.org/en-US/docs/Web/API/Client), [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) or [MessagePort](Web-API-MessagePort--5fbb540541.md) that sent the message.
        It defaults to `null`.
    - `ports` *[optional]*
      - : An array containing the [MessagePort](Web-API-MessagePort--5fbb540541.md) objects connected to the channel sending the message.
        It defaults to an empty array.

### Return value

A new [ExtendableMessageEvent](Web-API-ExtendableMessageEvent--eb6783cf72.md) object.

## Examples

```js
const options = {
  data: "hello message",
  source: MessagePortReference,
  ports: MessagePortListReference,
};

const myEME = new ExtendableMessageEvent("message", init);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableMessageEvent/ExtendableMessageEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableMessageEvent/ExtendableMessageEvent)

## See also

- [Using Service Workers](Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Channel Messaging](Web-API-Channel_Messaging_API--46f7d13a68.md)
