---
title: MDN — Positions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Positions
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f4c285dc6cf6300f52c6f7485a4ea37c34f4e7253c813459d6d27e873a700372
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 454
---

# MDN — Positions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Canvas API](../web-api/Web-API-Canvas_API--69725bfffc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Positions) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/tutorials/svg_from_scratch/positions/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/tutorials/svg_from_scratch/positions/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `tutorial-chapter`

## Reference text

[MDN PreviousNext — Web/SVG/Tutorials/SVG_from_scratch/Getting_started](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Positions)

In this article, we examine how Scalable Vector Graphics (SVG) represents the positions and sizes of objects within a drawing context, including the SVG coordinate system and what a "pixel" measurement means in a scalable context.

## The grid

For all elements, SVG uses a coordinate system or **grid** system similar to the one used by [canvas](../web-api/Web-API-Canvas_API--69725bfffc.md) (and by a whole lot of other computer drawing routines). That is, the top-left corner of the document is considered the point (0,0), the point of origin. Positions are then measured in pixels from the top-left corner, with the positive x direction being left to right, and the positive y direction being top to bottom.

[Source image: X, Y coordinate grid with a blue box in the middle.](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Positions/canvas_default_grid.png)

Note that this is slightly different than the way you're taught to graph as a kid (the y-axis is flipped). However, this is the same way elements in HTML are positioned.

## Pixels, user units, and the SVG user coordinate system

SVG graphics are drawn using a **user coordinate system**, where positions and lengths are expressed in **user units**. User units are the unitless coordinate values you write in SVG attributes such as `x`, `y`, `width`, and `height`.

When an SVG viewport is first created, one user unit corresponds to one CSS pixel. This is only the initial mapping, however. Features such as the `viewBox` attribute can transform the user coordinate system so that one user unit corresponds to more or fewer CSS pixels.

SVG also supports absolute units such as `cm`, `mm`, and `pt`. These are resolved into the user coordinate system before rendering.

We'll start with an `<svg>` root element:

```html
<svg width="200" height="200">…</svg>
```

The above element defines an SVG viewport that is 200 by 200 CSS pixels. Because no `viewBox` is specified, the initial mapping is used, so one user unit corresponds to one CSS pixel.

Let's add a `viewBox` attribute and render a square on the SVG viewport using a `<rect>` element:

```html live-sample___svg-user-units
<svg width="200" height="200" viewBox="0 0 100 100">
  <rect x="10" y="10" width="40" height="40" fill="royalblue" />
</svg>
```

```css hidden live-sample___svg-user-units
svg {
  border: 1px solid gray;
}
```

The SVG viewport is still 200 by 200 CSS pixels in size, but the `viewBox` defines a coordinate system spanning from `(0,0)` to `(100,100)` in user units. The browser maps this 100 × 100 user-unit coordinate system to the 200 × 200 CSS pixel viewport, so each user unit is rendered using 2 × 2 CSS pixels.

The example renders like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Positions)

The rectangle is positioned at `(10,10)` and is `40 × 40` user units in size inside the `viewBox`. However, because each user unit is rendered using 2 × 2 CSS pixels, the rectangle appears as an 80 × 80 CSS pixel square on the screen, 20 pixels from the left and top of the SVG edge.

[MDN PreviousNext — Web/SVG/Tutorials/SVG_from_scratch/Getting_started](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Positions)
