---
title: MDN — Viewport Segments API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Viewport_segments_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e948fa2eab104a429b1688ab4e16914481fc082469c14d22a411d85b9b92ede3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 479
upstream_status:
- experimental
---

# MDN — Viewport Segments API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSOM view API](Web-API-CSSOM_view_API--f7773632ba.md) · [DOMRect](Web-API-DOMRect--644afed58e.md) · [Device Posture API](Web-API-Device_Posture_API--aad80d5b5a.md) · [Using the Viewport Segments API](Web-API-Viewport_segments_API-Using--b47813bddb.md) · [WebGLRenderingContext: viewport() method](Web-API-WebGLRenderingContext-viewport--e13ceca3d2.md) · [CSS environment variables](../web-css/Web-CSS-Guides-Environment_variables--552a595ac8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Viewport_segments_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/viewport_segments_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/viewport_segments_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.Viewport.segments`

## Reference text

[MDN DefaultAPISidebar — Viewport Segments API](https://developer.mozilla.org/en-US/docs/Web/API/Viewport_segments_API)[MDN seecompattable](https://developer.mozilla.org/en-US/docs/Web/API/Viewport_segments_API)

The **Viewport Segments API** allows developers to access the position and dimensions of logically separate viewport segments using CSS and JavaScript. _Viewport segments_ are created when the viewport is split by one or more hardware features such as a fold or a hinge between separate displays. With the Viewport Segments API, developers can create responsive designs optimized for different viewport segment sizes and arrangements.

## Concepts and usage

Devices with multiple displays that are intended to act as different segments of the same display surface (think foldable or hinged screen smartphones) present some unique design challenges to developers. You can optimize your layout for the display as a single entity, but how can you ensure that design elements fit snugly on the different segments and are not cut into two pieces? And how can you prevent content from being hidden by the physical fold/join?

It may be important to know whether a user's device screen has a fold or join, what size the different segments are, whether they are the same size, and the orientation of the segments (whether they are side-by-side or top-to-bottom). The Viewport Segments API enables accessing the user's segmented device information with CSS and JavaScript features that provide access to the position and dimensions of each viewport segment within a display, including [@media](../web-css/Web-CSS-Reference-At-rules--media--680d5f3b8d.md) features to detect different horizontal and vertical region layouts.

For an explanation of how the API works, see [Using the Viewport Segments API](Web-API-Viewport_segments_API-Using--b47813bddb.md).

## Interfaces

- [Viewport](Web-API-WebGLRenderingContext-viewport--e13ceca3d2.md)
  - : Represents the device's viewport. Provides access to the [Viewport.segments](https://developer.mozilla.org/en-US/docs/Web/API/Viewport/segments) property, which returns an array of [DOMRect](Web-API-DOMRect--644afed58e.md) objects representing the position and dimensions of each viewport segment within a segmented display.

### Extensions to other interfaces

- [Window.viewport](https://developer.mozilla.org/en-US/docs/Web/API/Window/viewport)
  - : Returns a `Viewport` object instance, which provides information about the current state of the device's viewport.

## CSS features

- [horizontal-viewport-segments](../web-css/Web-CSS-Reference-At-rules--media-horizontal-viewport-segments--75d36d9dbf.md) `@media` feature
  - : Detects whether the device has a specified number of viewport segments laid out horizontally.
- [vertical-viewport-segments](../web-css/Web-CSS-Reference-At-rules--media-vertical-viewport-segments--b91bdc521f.md) `@media` feature
  - : Detects whether the device has a specified number of viewport segments laid out vertically.
- [Viewport segment environment variables](../web-css/Web-CSS-Reference-Values-env--659414c4d2.md)
  - : These [environment variables](../web-css/Web-CSS-Guides-Environment_variables-Using--52f8f4d8c7.md) provide access to the edge coordinates and dimensions of each viewport segment.

## Examples

You can find a complete example demonstrating usage of the above features in the [Viewport segment API demo](https://mdn.github.io/dom-examples/viewport-segments-api/).

If possible, you should view the demo on a foldable device. Current browser developer tools enable emulating foldable devices, but don't include emulation of the different physical segments.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Viewport_segments_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Viewport_segments_API)

## See also

- [Using the Viewport Segments API](Web-API-Viewport_segments_API-Using--b47813bddb.md)
- [CSSOM view API](Web-API-CSSOM_view_API--f7773632ba.md)
- [Device Posture API](Web-API-Device_Posture_API--aad80d5b5a.md)
- [CSS environment variables](../web-css/Web-CSS-Guides-Environment_variables--552a595ac8.md) module
- [Origin trial for Foldable APIs](https://developer.chrome.com/blog/foldable-apis-ot) via developer.chrome.com (2024)
