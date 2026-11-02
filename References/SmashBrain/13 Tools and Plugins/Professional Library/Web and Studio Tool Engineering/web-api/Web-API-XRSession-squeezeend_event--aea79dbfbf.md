---
title: 'MDN — XRSession: squeezeend event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRSession/squeezeend_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 53481e7663872098304db373ee8dfbe1726a4144455ebd6d6848f4eb86f9aa0f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 196
upstream_status:
- experimental
---

# MDN — XRSession: squeezeend event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [Inputs and input sources](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md) · [XRInputSourceEvent](Web-API-XRInputSourceEvent--48b5c95f76.md) · [XRSession](Web-API-XRSession--dbffcc4638.md) · [XRSession: squeeze event](Web-API-XRSession-squeeze_event--6e47bd4b58.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/squeezeend_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/squeezeend_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/squeezeend_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.XRSession.squeezeend_event`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/squeezeend_event)*[secure context required]*

The WebXR event **`squeezeend`** is sent to an [XRSession](Web-API-XRSession--dbffcc4638.md) when one of its input sources ends its [primary action](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md) or when an input source that's in the process of handling an ongoing primary action is disconnected without successfully completing the action.

Primary squeeze actions include things like users pressing triggers or buttons, tapping a touchpad, speaking a command, or performing a recognizable gesture when using a video tracking system or handheld controller with an accelerometer.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("squeezeend", (event) => { })

onsqueezeend = (event) => { }
```

## Event type

An [XRInputSourceEvent](Web-API-XRInputSourceEvent--48b5c95f76.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/squeezeend_event)

## Description

### Trigger

Triggered when users stop squeezing the controller, making a hand gesture that mimes grabbing something, or using (squeezing) a trigger.

### Use cases

The [squeezestart](Web-API-XRSession-squeezestart_event--d699f5ae5a.md) event is sent indicating that the user has begun a squeeze action.

If the primary squeeze action ends successfully, the session is sent a [squeeze](Web-API-XRSession-squeeze_event--6e47bd4b58.md) event.

A `squeezeend` event is sent to indicate that the squeeze action is no longer underway. This is sent whether the squeeze action succeeded or not.

## Examples

See the [`squeezestart`](Web-API-XRSession-squeezestart_event--d699f5ae5a.md) event for example code.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/squeezeend_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/squeezeend_event)
