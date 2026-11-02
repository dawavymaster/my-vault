---
title: 'MDN — CaptureController: zoomlevelchange event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/zoomlevelchange_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ee1f7a019475cff10924006ed4670f67127e2e7c8b449642bce7fb1261652d39
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 173
upstream_status:
- experimental
---

# MDN — CaptureController: zoomlevelchange event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CaptureController](Web-API-CaptureController--9b4921e5f7.md) · [CaptureController: decreaseZoomLevel() method](Web-API-CaptureController-decreaseZoomLevel--f4ffc88fc0.md) · [CaptureController: increaseZoomLevel() method](Web-API-CaptureController-increaseZoomLevel--f693a7cae4.md) · [CaptureController: resetZoomLevel() method](Web-API-CaptureController-resetZoomLevel--e4bdaf9d3e.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/zoomlevelchange_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/capturecontroller/zoomlevelchange_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/capturecontroller/zoomlevelchange_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.CaptureController.zoomlevelchange_event`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/zoomlevelchange_event)

The **`zoomlevelchange`** event of the [CaptureController](Web-API-CaptureController--9b4921e5f7.md) interface is fired when the captured display surface's zoom level changes.

Specifically, this occurs when:

- The [increaseZoomLevel()](Web-API-CaptureController-increaseZoomLevel--f693a7cae4.md), [decreaseZoomLevel()](Web-API-CaptureController-decreaseZoomLevel--f4ffc88fc0.md), or [resetZoomLevel()](Web-API-CaptureController-resetZoomLevel--e4bdaf9d3e.md) methods are called on a controller that is actively controlling a captured display surface.
- The user changes the zoom level in the captured surface.
- The user changes the captured display surface to another one that has a different zoom level.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("zoomlevelchange", (event) => { })

onzoomlevelchange = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Examples

### Basic `zoomlevelchange` usage

When a captured display surface's zoom level changes, a `zoomlevelchange` event fires on the controller, which can be used to run an event handler such as the following. This writes the updated zoom level to an output element of some kind.

```js
// Create controller and start capture
const controller = new CaptureController();
videoElem.srcObject = await navigator.mediaDevices.getDisplayMedia({
  controller,
});

// ...

controller.addEventListener(
  "zoomlevelchange",
  () => (outputElem.textContent = `${controller.zoomLevel}%`),
);
```

See [Using the Captured Surface Control API](Web-API-Screen_Capture_API-Captured_Surface_Control--183add5fbc.md) for a full working example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/zoomlevelchange_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/zoomlevelchange_event)

## See also

- [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md)
- [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md)
- [Using the Captured Surface Control API](Web-API-Screen_Capture_API-Captured_Surface_Control--183add5fbc.md)
