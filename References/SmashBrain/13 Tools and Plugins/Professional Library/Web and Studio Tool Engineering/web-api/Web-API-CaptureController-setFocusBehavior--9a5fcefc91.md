---
title: 'MDN — CaptureController: setFocusBehavior() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/setFocusBehavior
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ac32963b2bc2093c527fc63fd6cd379ee58fd69eea379ab011889d9c34c982f2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 203
upstream_status:
- experimental
---

# MDN — CaptureController: setFocusBehavior() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CaptureController](Web-API-CaptureController--9b4921e5f7.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaDevices: getDisplayMedia() method](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) · [MediaStreamTrack: getSettings() method](Web-API-MediaStreamTrack-getSettings--db5dee0684.md) · [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/setFocusBehavior) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/capturecontroller/setfocusbehavior/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/capturecontroller/setfocusbehavior/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CaptureController.setFocusBehavior`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/setFocusBehavior)*[secure context required]*

The [CaptureController](Web-API-CaptureController--9b4921e5f7.md) interface's **`setFocusBehavior()`** method controls whether the captured tab or window will be focused when an associated [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) fulfills, or whether the focus will remain with the tab containing the capturing app.

You can set this behavior multiple times before the [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) call, or once immediately after its `Promise` resolves. After that, the focus behavior is said to be finalized, and can't be changed.

## Syntax

```js-nolint
setFocusBehavior(focusBehavior)
```

### Parameters

- `focusBehavior`
  - : An enumerated value that describes whether the user agent should transfer focus to the captured display surface, or keep the capturing app focused. Possible values are `focus-captured-surface` (transfer focus) and `no-focus-change` (keep focus on the capturing app).

### Return value

None (`undefined`).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - The capture stream has been stopped.
    - The user chose to share a screen ([`displaySurface`](Web-API-MediaStreamTrack-getSettings--db5dee0684.md) type `monitor`) rather than a `browser` tab or `window` — you can't focus a monitor. In this case the exception is thrown after the [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) `Promise` resolves.
    - Enough time has elapsed after the [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) `Promise` fulfills that the focus behavior has been finalized.

## Examples

### Basic `setFocusBehavior()` usage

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/setFocusBehavior)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CaptureController/setFocusBehavior)

## See also

- [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md)
- [MediaDevices.getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md)
- [Better screen sharing with Conditional Focus](https://developer.chrome.com/docs/web-platform/conditional-focus/)
