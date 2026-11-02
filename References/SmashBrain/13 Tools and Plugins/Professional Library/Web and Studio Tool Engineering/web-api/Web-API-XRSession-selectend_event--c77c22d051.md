---
title: 'MDN — XRSession: selectend event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRSession/selectend_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 06033798767e7f52f29a7a4f3ef4203ba58da7bec5bfe352a54f53e0e010e462
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 286
upstream_status:
- experimental
---

# MDN — XRSession: selectend event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: beforexrselect event](Web-API-Element-beforexrselect_event--9651f67f9e.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [Inputs and input sources](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md) · [XRInputSourceEvent](Web-API-XRInputSourceEvent--48b5c95f76.md) · [XRSession](Web-API-XRSession--dbffcc4638.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/selectend_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/selectend_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/selectend_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.XRSession.selectend_event`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/selectend_event)*[secure context required]*

The WebXR event **`selectend`** is sent to an [XRSession](Web-API-XRSession--dbffcc4638.md) when one of its input sources ends its [primary action](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md) or when an input source that's in the process of handling an ongoing primary action is disconnected without successfully completing the action.

The [beforexrselect](Web-API-Element-beforexrselect_event--9651f67f9e.md) is fired before this event and can prevent this event from being raised.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("selectend", (event) => { })

onselectend = (event) => { }
```

## Event type

An [XRInputSourceEvent](Web-API-XRInputSourceEvent--48b5c95f76.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/selectend_event)

## Description

### Trigger

Triggered when the user stops to press triggers or buttons, taps a touchpad, speaks a command, or performs a recognizable gesture when using a video tracking system or handheld controller with an accelerometer.

### Use cases

The `selectend` and [selectstart](Web-API-XRSession-selectstart_event--ea90295e16.md) events tell you when you might want to display something to the user indicating that the primary action is going on. This might be drawing a controller with the activated button in a new color, or showing the targeted object being grabbed and moved around, starting when `selectstart` arrives and stopping when `selectend` is received.

The [select](Web-API-XRSession-select_event--601893eda2.md) event is the event that tells your code that the user has completed the action they want to complete. This might be as simple as throwing an object or pulling the trigger of a gun in a game, or as involved as placing a dragged object in a new location.

If your primary action is a simple trigger action and you don't need to animate anything while the trigger is engaged, you can ignore the `selectstart` and `selectend` events and act on the start event.

## Examples

See the [`selectstart`](Web-API-XRSession-selectstart_event--ea90295e16.md) event for example code.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/selectend_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/selectend_event)

## See also

- [select](Web-API-XRSession-select_event--601893eda2.md) and [selectstart](Web-API-XRSession-selectstart_event--ea90295e16.md)
- [beforexrselect](Web-API-Element-beforexrselect_event--9651f67f9e.md)
