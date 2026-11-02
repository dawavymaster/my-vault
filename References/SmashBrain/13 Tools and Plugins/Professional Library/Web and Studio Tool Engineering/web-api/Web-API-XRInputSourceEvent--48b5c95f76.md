---
title: MDN — XRInputSourceEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 345f0a68d556394c775b0daf00525cfff91b9b866f86144fb3899092a0d24a50
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 394
---

# MDN — XRInputSourceEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [Inputs and input sources](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md) · [XRFrame](Web-API-XRFrame--5189242084.md) · [XRFrame: getViewerPose() method](Web-API-XRFrame-getViewerPose--df6a05107d.md) · [XRInputSource](Web-API-XRInputSource--1995d92932.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsourceevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsourceevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRInputSourceEvent`

## Reference text

*[secure context required]*

The [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md)'s **`XRInputSourceEvent`** interface describes an event which has occurred on a WebXR user input device such as a hand controller, gaze tracking system, or motion tracking system. More specifically, they represent a change in the state of an [XRInputSource](Web-API-XRInputSource--1995d92932.md).

To learn more about handling inputs in a WebXR project, see the article [Inputs and input sources](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceEvent)

## Constructor

- [XRInputSourceEvent()](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceEvent/XRInputSourceEvent)
  - : Creates and returns a new `XRInputSourceEvent` object whose properties match those provided in the `eventInitDict` dictionary provided.

## Instance properties

- [frame](Web-API-XRInputSourceEvent-frame--cdbe0e1d6d.md) *[read-only]*
  - : An [XRFrame](Web-API-XRFrame--5189242084.md) object providing the needed information about the event frame during which the event occurred. This frame may have been rendered in the past rather than being a current frame. Because this is an _event_ frame, not an _animation_ frame, you cannot call the [XRFrame](Web-API-XRFrame--5189242084.md) method [getViewerPose()](Web-API-XRFrame-getViewerPose--df6a05107d.md) on it; instead, use [getPose()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getPose).
- [inputSource](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceEvent/inputSource) *[read-only]*
  - : An [XRInputSource](Web-API-XRInputSource--1995d92932.md) object indicating which input source generated the input event.

## Instance methods

_The `XRInputSourceEvent` interface doesn't define any methods; however, several methods are inherited from the parent interface, [Event](Web-API-Event--dafe6b375e.md)._

## Event types

- [select](Web-API-XRSession-select_event--601893eda2.md)
  - : Sent to an [XRSession](Web-API-XRSession--dbffcc4638.md) when the sending input source has fully completed a [primary action](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md).
- [selectend](Web-API-XRSession-selectend_event--c77c22d051.md)
  - : Sent to an [XRSession](Web-API-XRSession--dbffcc4638.md) when an ongoing [primary action](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md) ends, or when an input source with an ongoing primary action has been disconnected from the system.
- [selectstart](Web-API-XRSession-selectstart_event--ea90295e16.md)
  - : Sent to an [XRSession](Web-API-XRSession--dbffcc4638.md) when an input source begins its [primary action](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md), indicating that the user has begun a command-like input, such as pressing a trigger or button, issuing a spoken command, tapping on a touchpad, or the like.
- [squeeze](Web-API-XRSession-squeeze_event--6e47bd4b58.md)
  - : Sent to an [XRSession](Web-API-XRSession--dbffcc4638.md) when the sending input source has fully completed a [primary squeeze action](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md).
- [squeezeend](Web-API-XRSession-squeezeend_event--aea79dbfbf.md)
  - : Sent to an [XRSession](Web-API-XRSession--dbffcc4638.md) when an ongoing [primary squeeze action](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md) ends or when an input source with an ongoing primary squeeze action is disconnected.
- [squeezestart](Web-API-XRSession-squeezestart_event--d699f5ae5a.md)
  - : Sent to an [XRSession](Web-API-XRSession--dbffcc4638.md) when an input source begins its [primary squeeze action](Web-API-WebXR_Device_API-Inputs--bc77d6deed.md), indicating that the user has begun to grab, squeeze, or grip the controller.

## Examples

The code below sets up handlers for primary action events in order to determine when the user clicks on (shoots at/pokes at/whatever) objects in the scene.

```js
xrSession.addEventListener("select", (event) => {
  let targetRayPose = event.frame.getPose(
    event.inputSource.targetRaySpace,
    myRefSpace,
  );

  if (targetRayPose) {
    let hit = myHitTest(targetRayPose.transform);
    if (hit) {
      /* handle the hit */
    }
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourceEvent)
