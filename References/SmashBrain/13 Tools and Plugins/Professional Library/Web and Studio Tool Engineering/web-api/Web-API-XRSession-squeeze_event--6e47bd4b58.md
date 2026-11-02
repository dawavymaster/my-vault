---
title: 'MDN — XRSession: squeeze event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRSession/squeeze_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8a05aad4f1bea46c21ae067b87f11704d3e93b19256b6f3b481a3d3ff1fac038
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 301
upstream_status:
- experimental
---

# MDN — XRSession: squeeze event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [Inputs and input sources](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md) · [XRInputSourceEvent](Web-API-XRInputSourceEvent--48b5c95f76.md) · [XRSession](Web-API-XRSession--dbffcc4638.md) · [XRSession: squeezeend event](Web-API-XRSession-squeezeend_event--aea79dbfbf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/squeeze_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/squeeze_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/squeeze_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.XRSession.squeeze_event`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/squeeze_event)*[secure context required]*

The WebXR **`squeeze`** event is sent to an [XRSession](Web-API-XRSession--dbffcc4638.md) when one of the session's input sources has completed a [primary squeeze action](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md). Examples of common kinds of primary action are users pressing triggers or buttons, tapping a touchpad, speaking a command, or performing a recognizable gesture when using a video tracking system or handheld controller with an accelerometer.

For details on how the [squeezestart](Web-API-XRSession-squeezestart_event--d699f5ae5a.md), `squeeze`, and [squeezeend](Web-API-XRSession-squeezeend_event--aea79dbfbf.md) events work, and how you should react to them, see [Inputs and input sources](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md).

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("squeeze", (event) => { })

onsqueeze = (event) => { }
```

## Event type

An [XRInputSourceEvent](Web-API-XRInputSourceEvent--48b5c95f76.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/squeeze_event)

## Description

### Trigger

Triggered when users are squeezing the controller, making a hand gesture that mimes grabbing something, or using (squeezing) a trigger.

### Use cases

The [squeezestart](Web-API-XRSession-squeezestart_event--d699f5ae5a.md) event indicates that the user has begun a squeeze action.

If the primary squeeze action ends successfully, the session is sent a `squeeze` event.

A [squeezeend](Web-API-XRSession-squeezeend_event--aea79dbfbf.md) event is sent to indicate that the squeeze action is no longer underway. This is sent whether the squeeze action succeeded or not.

## Examples

The following example uses [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) to set up a handler for the `squeeze` event. The handler fetches the pose representing the target ray for `tracked-pointer` inputs and sends the pose's transform to a function called `myHandleSqueezeWithRay()`.

This code treats the squeeze as an instantaneous action that doesn't involve tracking an ongoing activity. If you need to track a squeeze action that isn't instantaneous, listen for the [squeezestart](Web-API-XRSession-squeezestart_event--d699f5ae5a.md) and [squeezeend](Web-API-XRSession-squeezeend_event--aea79dbfbf.md) events to sense when the squeeze action begins and ends.

```js
xrSession.addEventListener("squeeze", (event) => {
  if (event.inputSource.targetRayMode === "tracked-pointer") {
    let targetRayPose = event.frame.getPose(
      event.inputSource.targetRaySpace,
      myRefSpace,
    );
    if (targetRayPose) {
      myHandleSqueezeWithRay(targetRayPose.transform);
    }
  }
});
```

You can also set up a handler for `squeeze` events by setting the [XRSession](Web-API-XRSession--dbffcc4638.md) object's `onsqueeze` event handler property to a function that handles the event:

```js
xrSession.onsqueeze = (event) => {
  if (event.inputSource.targetRayMode === "tracked-pointer") {
    let targetRayPose = event.frame.getPose(
      event.inputSource.targetRaySpace,
      myRefSpace,
    );
    if (targetRayPose) {
      myHandleSqueezeWithRay(targetRayPose.transform);
    }
  }
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/squeeze_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/squeeze_event)

## See also

- [squeezestart](Web-API-XRSession-squeezestart_event--d699f5ae5a.md) and [squeezeend](Web-API-XRSession-squeezeend_event--aea79dbfbf.md) event
