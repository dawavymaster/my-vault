---
title: MDN — CaptureController
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CaptureController
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 37dc57d7ba9a1173d058dd2c9328bd6769d7c43c3334eb3be619df41313e1ca1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 211
upstream_status:
- experimental
---

# MDN — CaptureController

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CaptureController: decreaseZoomLevel() method](Web-API-CaptureController-decreaseZoomLevel--f4ffc88fc0.md) · [CaptureController: forwardWheel() method](Web-API-CaptureController-forwardWheel--9ed7778d30.md) · [CaptureController: getSupportedZoomLevels() method](Web-API-CaptureController-getSupportedZoomLevels--009e87af3a.md) · [CaptureController: increaseZoomLevel() method](Web-API-CaptureController-increaseZoomLevel--f693a7cae4.md) · [CaptureController: resetZoomLevel() method](Web-API-CaptureController-resetZoomLevel--e4bdaf9d3e.md) · [CaptureController: setFocusBehavior() method](Web-API-CaptureController-setFocusBehavior--9a5fcefc91.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/capturecontroller/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/capturecontroller/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CaptureController`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController)*[secure context required]*

The **`CaptureController`** interface provides methods that can be used to further manipulate a captured display surface (captured via [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md))

A `CaptureController` object is associated with a captured display surface by passing it into a `getDisplayMedia()` call as the value of the options object's `controller` property.

## Constructor

- [CaptureController()](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/CaptureController) *[experimental]*
  - : Creates a new `CaptureController` object instance.

## Instance properties

- [zoomLevel](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/zoomLevel) *[read-only]* *[experimental]*
  - : The captured display surface's current zoom level.

## Instance methods

- [decreaseZoomLevel()](Web-API-CaptureController-decreaseZoomLevel--f4ffc88fc0.md) *[experimental]*
  - : Decreases the captured display surface's zoom level by one increment.
- [forwardWheel()](Web-API-CaptureController-forwardWheel--9ed7778d30.md) *[experimental]*
  - : Starts forwarding [wheel](Web-API-Element-wheel_event--4e1097ed75.md) events fired on the referenced element to the viewport of an associated captured display surface.
- [getSupportedZoomLevels()](Web-API-CaptureController-getSupportedZoomLevels--009e87af3a.md) *[experimental]*
  - : Returns the different zoom levels supported by the captured display surface.
- [increaseZoomLevel()](Web-API-CaptureController-increaseZoomLevel--f693a7cae4.md) *[experimental]*
  - : Increases the captured display surface's zoom level by one increment.
- [resetZoomLevel()](Web-API-CaptureController-resetZoomLevel--e4bdaf9d3e.md) *[experimental]*
  - : Resets the captured display surface's zoom to its initial level, which is `100`.
- [setFocusBehavior()](Web-API-CaptureController-setFocusBehavior--9a5fcefc91.md) *[experimental]*
  - : Controls whether the captured tab or window will be focused or whether the focus will remain with the tab containing the capturing app.

## Events

- [zoomlevelchange](Web-API-CaptureController-zoomlevelchange_event--a59ef61583.md) *[experimental]*
  - : Fires when the captured display surface's zoom level changes.

## Examples

```js
// Create a new CaptureController instance
const controller = new CaptureController();

// Prompt the user to share a tab, window, or screen.
const stream = await navigator.mediaDevices.getDisplayMedia({ controller });

// Query the displaySurface value of the captured video track
const [track] = stream.getVideoTracks();
const displaySurface = track.getSettings().displaySurface;

if (displaySurface === "browser") {
  // Focus the captured tab.
  controller.setFocusBehavior("focus-captured-surface");
} else if (displaySurface === "window") {
  // Do not move focus to the captured window.
  // Keep the capturing page focused.
  controller.setFocusBehavior("no-focus-change");
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController)

## See also

- [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md)
- [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md)
- [Using the Element Capture and Region Capture APIs](Web-API-Screen_Capture_API-Element_Region_Capture--6e96b77b4e.md)
- [Using the Captured Surface Control API](Web-API-Screen_Capture_API-Captured_Surface_Control--183add5fbc.md)
- [Better screen sharing with Conditional Focus](https://developer.chrome.com/docs/web-platform/conditional-focus/)
