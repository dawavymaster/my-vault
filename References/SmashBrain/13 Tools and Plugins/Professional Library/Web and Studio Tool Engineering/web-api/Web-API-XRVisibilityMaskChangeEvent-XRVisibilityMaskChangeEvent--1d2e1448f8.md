---
title: 'MDN — XRVisibilityMaskChangeEvent: XRVisibilityMaskChangeEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent/XRVisibilityMaskChangeEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 36769623ee9cfa7157dd070cb1a022db6e298af75524f91fb34607bf458fc8a7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 158
upstream_status:
- experimental
---

# MDN — XRVisibilityMaskChangeEvent: XRVisibilityMaskChangeEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XRSession](Web-API-XRSession--dbffcc4638.md) · [XRView](Web-API-XRView--69bbf910d9.md) · [XRViewerPose: views property](Web-API-XRViewerPose-views--53b9958a27.md) · [XRVisibilityMaskChangeEvent](Web-API-XRVisibilityMaskChangeEvent--750a32cb68.md) · [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) · [Uint32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent/XRVisibilityMaskChangeEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrvisibilitymaskchangeevent/xrvisibilitymaskchangeevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrvisibilitymaskchangeevent/xrvisibilitymaskchangeevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.XRVisibilityMaskChangeEvent.XRVisibilityMaskChangeEvent`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent/XRVisibilityMaskChangeEvent)

The **`XRVisibilityMaskChangeEvent()`** constructor creates and returns a new [XRVisibilityMaskChangeEvent](Web-API-XRVisibilityMaskChangeEvent--750a32cb68.md) object.

## Syntax

```js-nolint
new XRVisibilityMaskChangeEvent(type, options)
```

### Parameters

- `type`
  - : A string containing the name of the event, which is always `visibilitymaskchange`.
- `options`
  - : An object that, _in addition of the properties defined in [Event()](https://developer.mozilla.org/en-US/docs/Web/API/Event/Event)_, can have the following properties:
    - `eye`
      - : The [eye](https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent/eye) the mask applies to.
    - `index`
      - : The index of the current [XRView](Web-API-XRView--69bbf910d9.md) in the [XRViewerPose.views](Web-API-XRViewerPose-views--53b9958a27.md) array.
    - `indices`
      - : A [Uint32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md) of values specifying the index position of each coordinate pair (not individual array index) inside the [`vertices`](#vertices) array that define the triangles used to draw the currently visible part of the scene displayed in the [XRView](Web-API-XRView--69bbf910d9.md).
    - `session`
      - : The [XRSession](Web-API-XRSession--dbffcc4638.md) to which the event belongs.
    - `vertices`
      - : A [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) of coordinates representing the set of possible coordinate values that may be used in a visibility mask. If this array is empty, the whole region of the `XRView` will be drawn.

### Return value

A new [XRVisibilityMaskChangeEvent](Web-API-XRVisibilityMaskChangeEvent--750a32cb68.md) object instance.

## Examples

See the main [`XRVisibilityMaskChangeEvent`](Web-API-XRVisibilityMaskChangeEvent--750a32cb68.md) page for an example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent/XRVisibilityMaskChangeEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent/XRVisibilityMaskChangeEvent)
