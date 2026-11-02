---
title: MDN — preserveAspectRatio
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/preserveAspectRatio
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4478ee70b739a8b8787854f08ed1be37b556c3f2514aef45a699d112135b0f10
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1321
---

# MDN — preserveAspectRatio

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) · [<image>](Web-SVG-Reference-Element-image--eaee3ac2cb.md) · [<marker>](Web-SVG-Reference-Element-marker--2d57f05807.md) · [<pattern>](Web-SVG-Reference-Element-pattern--5e0d223c5b.md) · [<svg>](Web-SVG-Reference-Element-svg--60b6fdde87.md) · [<symbol>](Web-SVG-Reference-Element-symbol--144acb750d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/preserveAspectRatio) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/preserveaspectratio/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/preserveaspectratio/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- spec-urls: `['https://drafts.csswg.org/filter-effects-1/#element-attrdef-feimage-preserveaspectratio', 'https://w3c.github.io/svgwg/svg2-draft/coords.html#PreserveAspectRatioAttribute']`

## Reference text

The **`preserveAspectRatio`** attribute indicates how an element with a viewBox providing a given [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio) must fit into a viewport with a different aspect ratio.

The aspect ratio of an SVG image is defined by the [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) attribute. Therefore, if `viewBox` isn't set, the `preserveAspectRatio` attribute has no effect on SVG's scaling (except in the case of the [image](Web-SVG-Reference-Element-image--eaee3ac2cb.md) element, where `preserveAspectRatio` behaves differently as described below).

## Syntax

```plain
preserveAspectRatio="<align> [<meet or slice>]"
```

The `preserveAspectRatio` attribute value consists of up to two keywords: a required alignment value and an optional `meet` or `slice` keyword.

The alignment value indicates whether to force uniform scaling and, if so, the alignment method to use in case the aspect ratio of the [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) doesn't match the aspect ratio of the viewport. `xMidYMid` is the default value. The alignment value must be one of the following keyword values:

- `none`
  - : Does not force uniform scaling. Scale the graphic content of the given element non-uniformly if necessary such that the element's bounding box exactly matches the viewport rectangle. Note that if `<align>` is `none`, then the optional `<meetOrSlice>` value is ignored.

- `xMinYMin`
  - : Forces uniform scaling.
    Align the `<min-x>` of the element's [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) with the smallest X value of the viewport.
    Align the `<min-y>` of the element's [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) with the smallest Y value of the viewport.

- `xMidYMin`
  - : Forces uniform scaling.
    Align the midpoint X value of the element's [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) with the midpoint X value of the viewport.
    Align the `<min-y>` of the element's [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) with the smallest Y value of the viewport.

- `xMaxYMin`
  - : Forces uniform scaling.
    Align the `<min-x>+<width>` of the element's [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) with the maximum X value of the viewport.
    Align the `<min-y>` of the element's [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) with the smallest Y value of the viewport.

- `xMinYMid`
  - : Forces uniform scaling.
    Align the `<min-x>` of the element's [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) with the smallest X value of the viewport.
    Align the midpoint Y value of the element's [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) with the midpoint Y value of the viewport.

- `xMidYMid`
  - : Forces uniform scaling.
    Align the midpoint X value of the element's [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) with the midpoint X value of the viewport.
    Align the midpoint Y value of the element's [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) with the midpoint Y value of the viewport. This is the default value.

- `xMaxYMid`
  - : Forces uniform scaling.
    Align the `<min-x>+<width>` of the element's [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) with the maximum X value of the viewport.
    Align the midpoint Y value of the element's [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) with the midpoint Y value of the viewport.

- `xMinYMax`
  - : Forces uniform scaling.
    Align the `<min-x>` of the element's [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) with the smallest X value of the viewport.
    Align the `<min-y>+<height>` of the element's [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) with the maximum Y value of the viewport.

- `xMidYMax`
  - : Forces uniform scaling.
    Align the midpoint X value of the element's [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) with the midpoint X value of the viewport.
    Align the `<min-y>+<height>` of the element's [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) with the maximum Y value of the viewport.

- `xMaxYMax`
  - : Forces uniform scaling.
    Align the `<min-x>+<width>` of the element's [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) with the maximum X value of the viewport.
    Align the `<min-y>+<height>` of the element's [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) with the maximum Y value of the viewport.

The following two keywords determine how the SVG should be scaled relative to the container's bounds. Specifying the `meet` or `slice` reference is optional and, if provided, it must be one only one of two keywords. `meet` is the default value.

- `meet`
  - : Scales the graphic such that:
    - The aspect ratio is preserved.
    - The entire [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) is visible within the viewport.
    - The [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) is scaled up as much as possible, while still meeting the other criteria.

    In this case, if the aspect ratio of the graphic does not match the viewport, some of the viewport will extend beyond the bounds of the [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) (i.e., the area into which the [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) will draw will be smaller than the viewport).

- `slice`
  - : Scales the graphic such that:
    - The aspect ratio is preserved.
    - The entire viewport is covered by the [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md).
    - The [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) is scaled down as much as possible, while still meeting the other criteria.

    In this case, if the aspect ratio of the [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) does not match the viewport, some of the [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) will extend beyond the bounds of the viewport (i.e., the area into which the [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) will draw is larger than the viewport).

## Examples

### Using `meet` when width > height

This example shows the use of `meet` when the element's `width` is greater than its `height`. It presents three variations, with three different alignment values: `xMidYMid`, `xMinYMid`, and `xMaxYMid`.

```css hidden
html,
body,
svg {
  height: 100%;
}

/* place flex element on each iframe body for responsiveness at different screen sizes */
body {
  display: flex;
}
```

```html-nolint
<svg viewBox="-1 -1 202 40" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <path
      id="smiley"
      d="M50,10 A40,40,1,1,1,50,90 A40,40,1,1,1,50,10 M30,40 Q36,35,42,40 M58,40 Q64,35,70,40 M30,60 Q50,75,70,60 Q50,75,30,60" />
  </defs>
```

```html
<rect x="0" y="0" width="60" height="30">
  <title>xMidYMid meet</title>
</rect>
<svg
  viewBox="0 0 100 100"
  width="60"
  height="30"
  preserveAspectRatio="xMidYMid meet"
  x="0"
  y="0">
  <use href="#smiley" />
</svg>
```

```html
<rect x="70" y="0" width="60" height="30">
  <title>xMinYMid meet</title>
</rect>
<svg
  viewBox="0 0 100 100"
  width="60"
  height="30"
  preserveAspectRatio="xMinYMid meet"
  x="70"
  y="0">
  <use href="#smiley" />
</svg>
```

```html
<rect x="140" y="0" width="60" height="30">
  <title>xMaxYMid meet</title>
</rect>
<svg
  viewBox="0 0 100 100"
  width="60"
  height="30"
  preserveAspectRatio="xMaxYMid meet"
  x="140"
  y="0">
  <use href="#smiley" />
</svg>
```

```html-nolint
</svg>
```

```css
path {
  fill: yellow;
  stroke: black;
  stroke-width: 8px;
  stroke-linecap: round;
  stroke-linejoin: round;
  pointer-events: none;
}

rect:hover,
rect:active {
  outline: 1px solid red;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/preserveAspectRatio)

### Using `slice` when width > height

This example shows the use of `slice` when the element's `width` is greater than its `height`. It presents three variations, with three different alignment values: `xMidYMin`, `xMidYMid`, and `xMidYMax`.

```css hidden
html,
body,
svg {
  height: 100%;
}

/* place flex element on each iframe body for responsiveness at different screen sizes */
body {
  display: flex;
}
```

```html-nolint
<svg viewBox="-1 -1 202 57" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <path
      id="smiley"
      d="M50,10 A40,40,1,1,1,50,90 A40,40,1,1,1,50,10 M30,40 Q36,35,42,40 M58,40 Q64,35,70,40 M30,60 Q50,75,70,60 Q50,75,30,60" />
  </defs>
```

```html
<rect x="0" y="15" width="60" height="30">
  <title>xMidYMin slice</title>
</rect>
<svg
  viewBox="0 0 100 100"
  width="60"
  height="30"
  preserveAspectRatio="xMidYMin slice"
  x="0"
  y="15">
  <use href="#smiley" />
</svg>
```

```html
<rect x="70" y="15" width="60" height="30">
  <title>xMidYMid slice</title>
</rect>
<svg
  viewBox="0 0 100 100"
  width="60"
  height="30"
  preserveAspectRatio="xMidYMid slice"
  x="70"
  y="15">
  <use href="#smiley" />
</svg>
```

```html
<rect x="140" y="15" width="60" height="30">
  <title>xMidYMax slice</title>
</rect>
<svg
  viewBox="0 0 100 100"
  width="60"
  height="30"
  preserveAspectRatio="xMidYMax slice"
  x="140"
  y="15">
  <use href="#smiley" />
</svg>
```

```html-nolint
</svg>
```

```css
path {
  fill: yellow;
  stroke: black;
  stroke-width: 8px;
  stroke-linecap: round;
  stroke-linejoin: round;
  pointer-events: none;
}

rect:hover,
rect:active {
  outline: 1px solid red;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/preserveAspectRatio)

### Using `meet` when height > width

This example shows the use of `meet` when the element's `height` is greater than its `width`. It presents three variations, with three different alignment values: `xMidYMin`, `xMidYMid`, and `xMidYMax`.

```css hidden
html,
body,
svg {
  height: 100%;
}

/* place flex element on each iframe body for responsiveness at different screen sizes */
body {
  display: flex;
}
```

```html-nolint
<svg viewBox="-1 -1 202 80" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <path
      id="smiley"
      d="M50,10 A40,40,1,1,1,50,90 A40,40,1,1,1,50,10 M30,40 Q36,35,42,40 M58,40 Q64,35,70,40 M30,60 Q50,75,70,60 Q50,75,30,60" />
  </defs>
```

```html
<rect x="0" y="0" width="30" height="75">
  <title>xMidYMin meet</title>
</rect>
<svg
  viewBox="0 0 100 100"
  width="30"
  height="75"
  preserveAspectRatio="xMidYMin meet"
  x="0"
  y="0">
  <use href="#smiley" />
</svg>
```

```html
<rect x="35" y="0" width="30" height="75">
  <title>xMidYMid meet</title>
</rect>
<svg
  viewBox="0 0 100 100"
  width="30"
  height="75"
  preserveAspectRatio="xMidYMid meet"
  x="35"
  y="0">
  <use href="#smiley" />
</svg>
```

```html
<rect x="70" y="0" width="30" height="75">
  <title>xMidYMax meet</title>
</rect>
<svg
  viewBox="0 0 100 100"
  width="30"
  height="75"
  preserveAspectRatio="xMidYMax meet"
  x="70"
  y="0">
  <use href="#smiley" />
</svg>
```

```html-nolint
</svg>
```

```css
path {
  fill: yellow;
  stroke: black;
  stroke-width: 8px;
  stroke-linecap: round;
  stroke-linejoin: round;
  pointer-events: none;
}

rect:hover,
rect:active {
  outline: 1px solid red;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/preserveAspectRatio)

### Using `slice` when height > width

This example shows the use of `slice` when the element's `height` is greater than its `width`. It presents three variations, with three different alignment values: `xMinYMid`, `xMidYMid`, and `xMaxYMid`.

```css hidden
html,
body,
svg {
  height: 100%;
}

/* place flex element on each iframe body for responsiveness at different screen sizes */
body {
  display: flex;
}
```

```html-nolint
<svg viewBox="-1 -1 202 80" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <path
      id="smiley"
      d="M50,10 A40,40,1,1,1,50,90 A40,40,1,1,1,50,10 M30,40 Q36,35,42,40 M58,40 Q64,35,70,40 M30,60 Q50,75,70,60 Q50,75,30,60" />
  </defs>
```

```html
<rect x="0" y="0" width="30" height="75">
  <title>xMinYMid slice</title>
</rect>
<svg
  viewBox="0 0 100 100"
  width="30"
  height="75"
  preserveAspectRatio="xMinYMid slice"
  x="0"
  y="0">
  <use href="#smiley" />
</svg>
```

```html
<rect x="35" y="0" width="30" height="75">
  <title>xMidYMid slice</title>
</rect>
<svg
  viewBox="0 0 100 100"
  width="30"
  height="75"
  preserveAspectRatio="xMidYMid slice"
  x="35"
  y="0">
  <use href="#smiley" />
</svg>
```

```html
<rect x="70" y="0" width="30" height="75">
  <title>xMaxYMid slice</title>
</rect>
<svg
  viewBox="0 0 100 100"
  width="30"
  height="75"
  preserveAspectRatio="xMaxYMid slice"
  x="70"
  y="0">
  <use href="#smiley" />
</svg>
```

```html-nolint
</svg>
```

```css
path {
  fill: yellow;
  stroke: black;
  stroke-width: 8px;
  stroke-linecap: round;
  stroke-linejoin: round;
  pointer-events: none;
}

rect:hover,
rect:active {
  outline: 1px solid red;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/preserveAspectRatio)

### Using the `none` alignment value

This example shows an element with the alignment value set to `none`.

```css hidden
html,
body,
svg {
  height: 100%;
}

/* place flex element on each iframe body for responsiveness at different screen sizes */
body {
  display: flex;
}
```

```html-nolint
<svg viewBox="-1 -1 192 62" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <path
      id="smiley"
      d="M50,10 A40,40,1,1,1,50,90 A40,40,1,1,1,50,10 M30,40 Q36,35,42,40 M58,40 Q64,35,70,40 M30,60 Q50,75,70,60 Q50,75,30,60" />
  </defs>
```

```html
<!-- none -->
<rect x="0" y="0" width="160" height="60">
  <title>none</title>
</rect>
<svg
  viewBox="0 0 100 100"
  width="160"
  height="60"
  preserveAspectRatio="none"
  x="0"
  y="0">
  <use href="#smiley" />
</svg>
```

```html-nolint
</svg>
```

```css
path {
  fill: yellow;
  stroke: black;
  stroke-width: 8px;
  stroke-linecap: round;
  stroke-linejoin: round;
  pointer-events: none;
}

rect:hover,
rect:active {
  outline: 1px solid red;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/preserveAspectRatio)

## Elements

You can use this attribute with the following SVG elements:

- [svg](Web-SVG-Reference-Element-svg--60b6fdde87.md)
- [symbol](Web-SVG-Reference-Element-symbol--144acb750d.md)
- [image](Web-SVG-Reference-Element-image--eaee3ac2cb.md)
- [feImage](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feImage)
- [marker](Web-SVG-Reference-Element-marker--2d57f05807.md)
- [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md)
- [view](Web-SVG-Reference-Element-view--f948f2ea23.md)

### feImage

For [feImage](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feImage), `preserveAspectRatio` defines how the referenced image should fit in the rectangle define by the `<feImage>` element.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><strong>&#x3C;align> &#x3C;meetOrSlice>?</strong></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>xMidYMid</code> <code>meet</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

### image

For [image](Web-SVG-Reference-Element-image--eaee3ac2cb.md), `preserveAspectRatio` defines how the referenced image should fit in the rectangle define by the `<image>` element.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><strong>&#x3C;align> &#x3C;meetOrSlice>?</strong></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>xMidYMid</code> <code>meet</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

### marker

For [marker](Web-SVG-Reference-Element-marker--2d57f05807.md), `preserveAspectRatio` indicates if a uniform scaling must be performed to fit the element viewport.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><strong>&#x3C;align> &#x3C;meetOrSlice>?</strong></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>xMidYMid</code> <code>meet</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

### pattern

For [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md), `preserveAspectRatio` indicates if a uniform scaling must be performed to fit the element viewport.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><strong>&#x3C;align> &#x3C;meetOrSlice>?</strong></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>xMidYMid</code> <code>meet</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

### svg

For [svg](Web-SVG-Reference-Element-svg--60b6fdde87.md), `preserveAspectRatio` indicates if a uniform scaling must be performed to fit the element viewport.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><strong>&#x3C;align> &#x3C;meetOrSlice>?</strong></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>xMidYMid</code> <code>meet</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

### symbol

For [symbol](Web-SVG-Reference-Element-symbol--144acb750d.md), `preserveAspectRatio` indicates if a uniform scaling must be performed to fit the element viewport.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><strong>&#x3C;align> &#x3C;meetOrSlice>?</strong></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>xMidYMid</code> <code>meet</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

### view

For [view](Web-SVG-Reference-Element-view--f948f2ea23.md), `preserveAspectRatio` indicates if a uniform scaling must be performed to fit the element viewport.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td><strong>&#x3C;align> &#x3C;meetOrSlice>?</strong></td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>xMidYMid</code> <code>meet</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/preserveAspectRatio)
