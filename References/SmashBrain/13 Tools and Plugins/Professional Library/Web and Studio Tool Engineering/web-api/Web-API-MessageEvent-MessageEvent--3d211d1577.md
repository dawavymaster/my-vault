---
title: 'MDN — MessageEvent: MessageEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/MessageEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 70353620f1d2921ce0de0d1db7614419954ca7049aa5e104fcaba720fcbaa44e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 180
---

# MDN — MessageEvent: MessageEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ExtendableMessageEvent](Web-API-ExtendableMessageEvent--eb6783cf72.md) · [MessageEvent](Web-API-MessageEvent--5a85075934.md) · [MessagePort](Web-API-MessagePort--5fbb540541.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) · [Window](Web-API-Window--0813be973f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/MessageEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/messageevent/messageevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/messageevent/messageevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.MessageEvent.MessageEvent`

## Reference text

*[worker availability: see upstream page]*

The **`MessageEvent()`** constructor creates a new [MessageEvent](Web-API-MessageEvent--5a85075934.md) object.

## Syntax

```js-nolint
new MessageEvent(type)
new MessageEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers always set it to `message`.
- `options` *[optional]*
  - : An object that, _in addition of the properties defined in [Event()](https://developer.mozilla.org/en-US/docs/Web/API/Event/Event)_, can have the following properties:
    - `data` *[optional]*
      - : The data you want contained in the MessageEvent.
        This can be of any data type, and will default to `null` if not specified.
    - `origin` *[optional]*
      - : A string representing the origin of the message emitter.
        This defaults to an empty string (`''`) if not specified.
    - `lastEventId` *[optional]*
      - : A string representing a unique ID for the event.
        This defaults to an empty string ("") if not specified.
    - `source` *[optional]*
      - : A `MessageEventSource` (which can be a [Window](Web-API-Window--0813be973f.md), a [MessagePort](Web-API-MessagePort--5fbb540541.md),
        or a [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) object) representing the message emitter.
        This defaults to `null` if not set.
    - `ports` *[optional]*
      - : An array of [MessagePort](Web-API-MessagePort--5fbb540541.md) objects containing all [MessagePort](Web-API-MessagePort--5fbb540541.md) objects sent with the message, in order.
        This defaults to an empty array (`[]`) if not specified.

### Return value

A new [MessageEvent](Web-API-MessageEvent--5a85075934.md) object.

## Examples

```js
const myMessage = new MessageEvent("message", {
  data: "hello",
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/MessageEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/MessageEvent)

## See also

- [ExtendableMessageEvent](Web-API-ExtendableMessageEvent--eb6783cf72.md) — similar to this interface but used in interfaces that needs to give more flexibility to authors.
