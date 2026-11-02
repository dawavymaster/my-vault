---
title: 'MDN — XRVisibilityMaskChangeEvent: vertices property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent/vertices
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 871c6591f336b26da68b8f0487c253398b36a4363969f4a844a27ddea12b00c8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 262
upstream_status:
- experimental
---

# MDN — XRVisibilityMaskChangeEvent: vertices property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XRVisibilityMaskChangeEvent](Web-API-XRVisibilityMaskChangeEvent--750a32cb68.md) · [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent/vertices) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrvisibilitymaskchangeevent/vertices/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrvisibilitymaskchangeevent/vertices/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XRVisibilityMaskChangeEvent.vertices`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent/vertices)

The read-only **`vertices`** property of the [XRVisibilityMaskChangeEvent](Web-API-XRVisibilityMaskChangeEvent--750a32cb68.md) interface is an array representing all the coordinate values that may be used in the visibility mask. If this array is empty, the whole region of the `XRView` will be drawn.

## Value

A [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md).

## Description

Each pair of values available in the `vertices` array represents the `x` and `y` coordinate values of a point on a flat mask in clip space. So for example, a simple square mask might be represented by the following array:

```plain
[0, 0, 0, 1, 1, 1, 1, 0]
```

which represents the x,y coordinates (0,0), (0,1), (1,1), and (1,0). These coordinates the boundary of the visibility mask — the region of the display that is actually visible to the user. Anything outside the mask is not visible to the user, and does not need to be drawn. It can be skipped to improve performance.

The [indices](https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent/indices) array specifies the index position of each coordinate pair (not individual array index) inside the `vertices` array that define the triangles used to draw the currently visible part of the scene displayed in the `XRView`. The number of contained values should therefore be a multiple of three. A sample `indices` array related to the above `vertices` example might looks like this:

```plain
[0,1,2,0,3,2]
```

Which represent two triangles represented by coordinate pairs 0, 1, and 2, and 0, 3, and 2, which can be used to create a basic mesh. The `vertices` and `indices` arrays are designed to be passed to a graphics library.

## Examples

See the main [`XRVisibilityMaskChangeEvent`](Web-API-XRVisibilityMaskChangeEvent--750a32cb68.md) page for an example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent/vertices)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent/vertices)

## See also

- [XRVisibilityMaskChangeEvent.indices](https://developer.mozilla.org/en-US/docs/Web/API/XRVisibilityMaskChangeEvent/indices)
