---
title: MDN — `horizontal-viewport-segments` CSS media feature
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/horizontal-viewport-segments
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 91e457addfe6c9e7b51a22bd058ae0958a1819c8408819b7b56d5c78eb22bebb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 412
upstream_status:
- experimental
---

# MDN — `horizontal-viewport-segments` CSS media feature

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Device Posture API](../web-api/Web-API-Device_Posture_API--aad80d5b5a.md) · [Viewport Segments API](../web-api/Web-API-Viewport_segments_API--b9be0872c5.md) · [Using the Viewport Segments API](../web-api/Web-API-Viewport_segments_API-Using--b47813bddb.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`@media` CSS at-rule](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) · [`vertical-viewport-segments` CSS media feature](Web-CSS-Reference-At-rules--media-vertical-viewport-segments--b91bdc521f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/horizontal-viewport-segments) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@media/horizontal-viewport-segments/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@media/horizontal-viewport-segments/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-media-feature`
- browser-compat: `css.at-rules.media.horizontal-viewport-segments`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/horizontal-viewport-segments)

The **`horizontal-viewport-segments`** [CSS](Web-CSS--2f6ea8623d.md) [media feature](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) detects whether the device has a specified number of viewport segments laid out horizontally (side by side).

Related to the [Viewport Segments API](../web-api/Web-API-Viewport_segments_API--b9be0872c5.md), the `vertical-viewport-segments` feature can be used to create responsive designs that work well on multi-viewport devices — devices with a display that is divided into logically separate viewport segments, such as foldable or hinged devices.

## Syntax

The `horizontal-viewport-segments` feature is specified as an [integer](Web-CSS-Reference-Values-integer--909c18c811.md) value of `1` or greater, representing the number of horizontal viewport segments the device has.

- The value will be `1` for:
  - A non-foldable device (for example, a standard single-screen smartphone or tablet)
  - A foldable device that is either unfolded or closed (in the [`continuous` device posture](../web-api/Web-API-Device_Posture_API--aad80d5b5a.md)).
  - A two-screen hinged device or a foldable device that is currently folded and is oriented vertically so the segments are on top of each other.
- The value will be `2` for a two-screen hinged device or a foldable device that is currently folded (in the [`folded` device posture](../web-api/Web-API-Device_Posture_API--aad80d5b5a.md)) and is oriented horizontally so the segments are side by side.
- The value may be greater than `2` for foldable devices with more than one fold.

## Examples

### Basic `horizontal-viewport-segments` usage

In this snippet we use a `horizontal-viewport-segments` media query to handle the case of foldable devices where the segments are side-by-side.

We set the left container to have a width equal to the left segment width (`env(viewport-segment-width 0 0)`), and the right container to have a width equal to the right segment width (`env(viewport-segment-width 1 0)`).

To calculate how much width the fold takes up in between the two, we subtract the left edge offset of the right container from the right edge offset of the left container (`calc(env(viewport-segment-left 1 0) - env(viewport-segment-right 0 0));`).

```css
.wrapper {
  height: 100%;
  display: flex;
}

@media (horizontal-viewport-segments: 2) {
  .wrapper {
    flex-direction: row;
  }

  .list-view {
    width: env(viewport-segment-width 0 0);
  }

  .fold {
    width: calc(
      env(viewport-segment-left 1 0) - env(viewport-segment-right 0 0)
    );
    background-color: black;
    height: 100%;
  }

  .detail-view {
    width: env(viewport-segment-width 1 0);
  }
}
```

See our [Viewport segment API demo](https://mdn.github.io/dom-examples/viewport-segments-api/) for a full working demo ([source code](https://github.com/mdn/dom-examples/tree/main/viewport-segments-api)). Also check out [Using the Viewport Segments API](../web-api/Web-API-Viewport_segments_API-Using--b47813bddb.md) for a full demo explanation.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/horizontal-viewport-segments)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/horizontal-viewport-segments)

## See also

- [vertical-viewport-segments](Web-CSS-Reference-At-rules--media-vertical-viewport-segments--b91bdc521f.md) `@media` feature
- [Viewport Segments API](../web-api/Web-API-Viewport_segments_API--b9be0872c5.md)
- [Origin trial for Foldable APIs](https://developer.chrome.com/blog/foldable-apis-ot) via developer.chrome.com (2024)
