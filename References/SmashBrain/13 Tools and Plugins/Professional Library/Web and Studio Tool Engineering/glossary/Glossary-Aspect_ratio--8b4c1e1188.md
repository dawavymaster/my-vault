---
title: MDN — Aspect ratio
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Aspect_ratio
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 66658eb3dabbdbc1d4cadf5288e1cae6500e9946ec63bfe604861f4183a39838
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 257
---

# MDN — Aspect ratio

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Viewport](Glossary-Viewport--80a2af57d9.md) · [CSS box sizing](../web-css/Web-CSS-Guides-Box_sizing--0696515fd8.md) · [Understanding and setting aspect ratios](../web-css/Web-CSS-Guides-Box_sizing-Aspect_ratios--ca21c10485.md) · [`fit-content` CSS keyword](../web-css/Web-CSS-Reference-Values-fit-content--7f44424aeb.md) · [`<ratio>` CSS type](../web-css/Web-CSS-Reference-Values-ratio--554db1b43f.md) · [viewBox](../web-svg/Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Aspect_ratio) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/aspect_ratio/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/aspect_ratio/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

An **aspect ratio** is the proportional relationship between an element or [viewport](Glossary-Viewport--80a2af57d9.md)'s width and height. It is represented as a [ratio](../web-css/Web-CSS-Reference-Values-ratio--554db1b43f.md) of two numbers.

Having an aspect ratio, whether it's an inherent aspect ratio like with images and videos or if it's extrinsically set, maintains the intended proportions of an element. You can also query an element or viewport's aspect, which is useful in developing flexible components and layouts.

In CSS, the [ratio](../web-css/Web-CSS-Reference-Values-ratio--554db1b43f.md) data type is written as `width / height` (e.g., `1 / 1` for a square, `16 / 9` for widescreen) or a single number, in which case the number represents the width and the height is `1`.

```css
.wideBox {
  aspect-ratio: 5 / 2;
}
.tallBox {
  aspect-ratio: 0.25;
}
```

In SVG, the aspect ratio is defined by a four-value [`viewBox`](../web-svg/Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) attribute. The first two values are the smallest X and Y origin coordinates the SVG can have, and the second two values are the width and height which set the aspect ratio of the SVG.

```svg
<svg viewBox="0 0 300 100" xmlns="http://www.w3.org/2000/svg"></svg>
```

In JavaScript APIs, querying an aspect ratio returns a double-precision floating-point number representing the width divided by height. You can also use JavaScript to set an element's aspect ratio. For example, setting an aspect ratio constraint for a 1920x1080 video using the [MediaTrackConstraint.aspectRatio](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraint/aspectRatio) property would be computed as 16/9, or 1920/1080, which is `1.7777777778`:

```js
const constraints = {
  width: 1920,
  height: 1080,
  aspectRatio: 1.777777778,
};

myTrack.applyConstraints(constraints);
```

## See also

- CSS [aspect-ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/aspect-ratio) property
- [Understanding aspect ratios](../web-css/Web-CSS-Guides-Box_sizing-Aspect_ratios--ca21c10485.md) guide
- [CSS box sizing](../web-css/Web-CSS-Guides-Box_sizing--0696515fd8.md) module
- Related glossary terms:
  - [intrinsic size](https://developer.mozilla.org/en-US/docs/Glossary/intrinsic%20size)
- CSS [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content), [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content), and [fit-content](../web-css/Web-CSS-Reference-Values-fit-content--7f44424aeb.md) property values.
