---
title: 'MDN — XRSession: selectstart event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRSession/selectstart_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a60cef8c83dc370ddd0bb2abe9336867ecd7d1bca5685f5e6f926ddecdb71471
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 552
upstream_status:
- experimental
---

# MDN — XRSession: selectstart event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: beforexrselect event](Web-API-Element-beforexrselect_event--9651f67f9e.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [Inputs and input sources](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md) · [XRInputSourceEvent](Web-API-XRInputSourceEvent--48b5c95f76.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/selectstart_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/selectstart_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/selectstart_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.XRSession.selectstart_event`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/selectstart_event)*[secure context required]*

The [WebXR](Web-API-WebXR_Device_API--c6e2cceb99.md) **`selectstart`** event is sent to an [XRSession](Web-API-XRSession--dbffcc4638.md) when the user begins a [primary action](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md) on one of its input sources.

The [beforexrselect](Web-API-Element-beforexrselect_event--9651f67f9e.md) is fired before this event and can prevent this event from being raised.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("selectstart", (event) => { })

onselectstart = (event) => { }
```

## Event type

An [XRInputSourceEvent](Web-API-XRInputSourceEvent--48b5c95f76.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/selectstart_event)

## Description

### Trigger

Triggered when the user presses triggers or buttons, taps a touchpad, speaks a command, or performs a recognizable gesture when using a video tracking system or handheld controller with an accelerometer.

### Use cases

The `selectstart` and [selectend](Web-API-XRSession-selectend_event--c77c22d051.md) events tell you when you might want to display something to the user indicating that the primary action is going on. This might be drawing a controller with the activated button in a new color, or showing the targeted object being grabbed and moved around, starting when `selectstart` arrives and stopping when `selectend` is received.

The [select](Web-API-XRSession-select_event--601893eda2.md) event tells your code that the user has completed the action they want to complete. This might be as simple as throwing an object or pulling the trigger of a gun in a game, or as involved as placing a dragged object in a new location.

If your primary action is a simple trigger action and you don't need to animate anything while the trigger is engaged, you can ignore the `selectstart` and `selectend` events and act on the start event.

## Examples

The following example uses [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) to establish handlers for the selection events: `selectstart`, [selectend](Web-API-XRSession-selectend_event--c77c22d051.md), and [select](Web-API-XRSession-select_event--601893eda2.md). This snippet is the core of an event handler to allow the user to grab objects in the scene and move them around.

In this case, a single function is used to handle all three events, allowing them to share certain code that's the same regardless of which of the three events is received. Only after completing those tasks does the `onSelectionEvent()` function below dispatch the action out to a specialized function to handle things.

After checking to ensure that the received event is a `tracked-pointer` event (the only kind we handle here), the target ray's pose is obtained using [getPose()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getPose).

If the target ray pose was fetched successfully, the code then uses the value of [Event](Web-API-Event--dafe6b375e.md) property [type](https://developer.mozilla.org/en-US/docs/Web/API/Event/type) to route control to an appropriate function to handle the event which arrived:

- For `selectstart` events, a `myBeginTracking()` function is called with the target ray pose's [matrix](Web-API-XRRigidTransform-matrix--e0c7f38821.md). The `myBeginTracking()` function would presumably start the presentation of the object-dragging process, using the transform to perform a hit test, determining which object to pick up. `myBeginTracking()` returns an object representing the object the user has begun to drag.
- Upon receiving a `select` event, the `myDropObject()` function is called with the target object, and the current target ray pose transform as inputs. This places the object into its new position in the world and triggers any effects that may arise, like scheduling an animation of a splash if dropped in water, etc.
- The `selectend` event results in a `myStopTracking()` function being called with the object being dragged and the final target ray pose's transform.

```js
xrSession.addEventListener("selectstart", onSelectionEvent);
xrSession.addEventListener("select", onSelectionEvent);
xrSession.addEventListener("selectend", onSelectionEvent);

function onSelectionEvent(event) {
  let source = event.inputSource;
  let targetObj = null;

  if (source.targetRayMode !== "tracked-pointer") {
    return;
  }

  let targetRayPose = event.frame.getPose(source.targetRaySpace, myRefSpace);
  if (!targetRayPose) {
    return;
  }

  switch (event.type) {
    case "selectstart":
      targetObj = myBeginTracking(targetRayPose.matrix);
      break;
    case "select":
      myDropObject(targetObj, targetRayPose.matrix);
      break;
    case "selectend":
      myStopTracking(targetObj, targetRayPose.matrix);
      break;
  }
}
```

You can also set up a handler for `selectend` events by setting the [XRSession](Web-API-XRSession--dbffcc4638.md) object's `onselectend` event handler property to a function that handles the event:

```js
xrSession.onselectstart = onSelectionEvent;
xrSession.onselect = onSelectionEvent;
xrSession.onselectend = onSelectionEvent;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/selectstart_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/selectstart_event)

## See also

- [select](Web-API-XRSession-select_event--601893eda2.md) and [selectend](Web-API-XRSession-selectend_event--c77c22d051.md)
- [beforexrselect](Web-API-Element-beforexrselect_event--9651f67f9e.md)
