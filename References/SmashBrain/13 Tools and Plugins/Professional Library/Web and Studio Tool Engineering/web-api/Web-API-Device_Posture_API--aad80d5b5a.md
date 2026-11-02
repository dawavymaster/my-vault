---
title: MDN — Device Posture API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Device_Posture_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d16a14bfb4ed5fdf0082d17f1ebe7f3dcb826ae88c8e4778a5026d24e936058a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 370
upstream_status:
- experimental
---

# MDN — Device Posture API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Viewport Segments API](Web-API-Viewport_segments_API--b9be0872c5.md) · [`device-posture` CSS media feature](../web-css/Web-CSS-Reference-At-rules--media-device-posture--1f66c924ed.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Device_Posture_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/device_posture_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/device_posture_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.DevicePosture`

## Reference text

[MDN DefaultAPISidebar — Device Posture API](https://developer.mozilla.org/en-US/docs/Web/API/Device_Posture_API)[MDN seecompattable](https://developer.mozilla.org/en-US/docs/Web/API/Device_Posture_API)

The **Device Posture API** allows developers to create user interfaces that adapt to a foldable device's posture and respond to posture changes.

## Concepts and usage

Foldable devices present unique design challenges to developers — they can be used like a regular flat screen or like a book. In addition, some of them feature a single folded screen, and some of them feature two screens with a hinged join in the middle. Care must be taken to ensure that content is not hidden by the physical join, or rendered difficult to read due to close proximity to the central fold.

The Device Posture API defines **postures**, which indicate the current physical folding state of a device. The current available postures are:

- `continuous`
  - : Indicates a flat screen state. Foldable devices are `continuous` while they are flat; either fully opened or fully closed. Non-foldable devices are considered flat and therefore always `continuous` — this includes seamless curved displays and standard desktop, laptop, tablet, and mobile screens.
    [Source image: A selection of flat screens including mobiles and tablets, and a seamless curved display](https://developer.mozilla.org/en-US/docs/Web/API/Device_Posture_API/continuous-screens.png)
- `folded`
  - : Indicates a folded screen state. Foldable devices are `folded` while used in a book or laptop posture.
    [Source image: A selection of folded screens, including foldable mobiles and tablets in book and laptop postures](https://developer.mozilla.org/en-US/docs/Web/API/Device_Posture_API/folded-screens.png)

The Device Posture API includes features enabling you to run scripts and vary layouts depending on current device posture and posture changes.

## CSS features

- [device-posture](../web-css/Web-CSS-Reference-At-rules--media-device-posture--1f66c924ed.md) `@media` feature
  - : Detects the device's current posture.

## Interfaces

- [DevicePosture](https://developer.mozilla.org/en-US/docs/Web/API/DevicePosture)
  - : Represents the device's posture, providing access to the current posture `type` and a `change` event that fires on posture change.

### Extensions to other interfaces

- [Navigator.devicePosture](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/devicePosture)
  - : The entry point for the Device Posture API — returns the browser's `DevicePosture` object.

## Examples

You can find a complete example showing all of the features in action in the [Device Posture API demo](https://mdn.github.io/dom-examples/device-posture-api/).

If possible, you should view this on a foldable device. Current browser developer tools enable emulating foldable devices, but don't include emulation of partially folded devices — only fully open or closed — so they will always return `continuous`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Device_Posture_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Device_Posture_API)

## See also

- [Viewport Segments API](Web-API-Viewport_segments_API--b9be0872c5.md)
- [Origin trial for Foldable APIs](https://developer.chrome.com/blog/foldable-apis-ot) on developer.chrome.com (2024)
