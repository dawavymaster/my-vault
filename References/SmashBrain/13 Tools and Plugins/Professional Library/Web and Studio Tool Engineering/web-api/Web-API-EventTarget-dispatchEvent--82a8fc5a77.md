---
title: 'MDN — EventTarget: dispatchEvent() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/dispatchEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6702c92889e163088f99c37f5bc835179dfaad4435b80bbecda14bb1d20a0f28
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 244
---

# MDN — EventTarget: dispatchEvent() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DOM events](Web-API-Document_Object_Model-Events--0f770d0111.md) · [Event](Web-API-Event--dafe6b375e.md) · [Event: preventDefault() method](Web-API-Event-preventDefault--09dc14c50e.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [JavaScript execution model](../web-javascript/Web-JavaScript-Reference-Execution_model--63ab8b6c73.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/dispatchEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/eventtarget/dispatchevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/eventtarget/dispatchevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.EventTarget.dispatchEvent`

## Reference text

*[worker availability: see upstream page]*

The **`dispatchEvent()`** method of the [EventTarget](Web-API-EventTarget--2559768534.md) sends an [Event](Web-API-Event--dafe6b375e.md) to the object, (synchronously) invoking the affected
event listeners in the appropriate order. The normal event processing
rules (including the capturing and optional bubbling phase) also apply to events
dispatched manually with `dispatchEvent()`.

Calling `dispatchEvent()` is the last step to _firing an event_. The event
should have already been created and initialized using an [Event()](https://developer.mozilla.org/en-US/docs/Web/API/Event/Event) constructor.

> [!NOTE]
> When calling this method, the [Event.target](https://developer.mozilla.org/en-US/docs/Web/API/Event/target) property is initialized to the current `EventTarget`.

Unlike "native" events, which the browser fires by queuing a task on the [event loop](../web-javascript/Web-JavaScript-Reference-Execution_model--63ab8b6c73.md), `dispatchEvent()` invokes all applicable event handlers synchronously before returning. The read-only [`isTrusted`](https://developer.mozilla.org/en-US/docs/Web/API/Event/isTrusted) property is `true` for native events and `false` for events dispatched with `dispatchEvent()`.

## Syntax

```js-nolint
dispatchEvent(event)
```

### Parameters

- `event`
  - : The [Event](Web-API-Event--dafe6b375e.md) object to dispatch. Its [Event.target](https://developer.mozilla.org/en-US/docs/Web/API/Event/target) property will be set to the current [EventTarget](Web-API-EventTarget--2559768534.md).

### Return value

`false` if `event` is cancelable, and at least one of the event handlers which received `event` called [Event.preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md). Otherwise `true`.

### Exceptions

- `InvalidStateError` [DomException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the event's type was not specified during event initialization.

> [!WARNING]
> Exceptions thrown by event handlers are reported as uncaught exceptions. The event
> handlers run on a nested callstack; they block the caller until they complete, but
> exceptions do not propagate to the caller.

## Example

See [Creating and dispatching events](Web-API-Document_Object_Model-Events--0f770d0111.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/dispatchEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/dispatchEvent)

## See also

- The [Event object reference](Web-API-Event--dafe6b375e.md)
