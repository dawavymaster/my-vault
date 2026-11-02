---
title: MDN — `minmax()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/minmax
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: eb2c2a233f39f0f15f470295fa86ae1a7f8ce9328746dfb448e15ace834c4e09
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 360
---

# MDN — `minmax()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) · [Basic concepts of grid layout](Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md) · [Grids, logical values, and writing modes](Web-CSS-Guides-Grid_layout-Logical_values_and_writing_modes--d956d1d2cc.md) · [`align-content` CSS property](Web-CSS-Reference-Properties-align-content--fd25c475d6.md) · [`flex` CSS property](Web-CSS-Reference-Properties-flex--8a44a2eb92.md) · [`grid-auto-columns` CSS property](Web-CSS-Reference-Properties-grid-auto-columns--1bf52612b3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/minmax) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/minmax/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/minmax/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.properties.grid-template-columns.minmax`

## Reference text

The **`minmax()`** [CSS function](Web-CSS-Reference-Values-Functions--3a99218b28.md) defines a size range greater than or equal to _min_ and less than or equal to _max_. It is used with [CSS grids](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md).

[MDN InteractiveExample — CSS Demo: minmax()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/minmax)

```css interactive-example-choice
grid-template-columns: minmax(20px, auto) 1fr 1fr;
```

```css interactive-example-choice
grid-template-columns: minmax(0, 1fr) minmax(0, 1fr) minmax(0, 1fr);
```

```css interactive-example-choice
grid-template-columns: minmax(2ch, 10ch) 1fr 1fr;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="example-container">
    <div class="transition-all" id="example-element">
      <div>One. This column has more text in it.</div>
      <div>Two</div>
      <div>Three</div>
      <div>Four</div>
      <div>Five</div>
    </div>
  </div>
</section>
```

```css interactive-example
#example-element {
  border: 1px solid #c5c5c5;
  display: grid;
  grid-gap: 10px;
  width: 250px;
}

#example-element > div {
  background-color: rgb(0 0 255 / 0.2);
  border: 3px solid blue;
  text-align: left;
}
```

## Syntax

```css
/* <inflexible-breadth>, <track-breadth> values */
minmax(200px, 1fr)
minmax(400px, 50%)
minmax(30%, 300px)
minmax(100px, max-content)
minmax(min-content, 400px)
minmax(max-content, auto)
minmax(auto, 300px)
minmax(min-content, auto)

/* <fixed-breadth>, <track-breadth> values */
minmax(200px, 1fr)
minmax(30%, 300px)
minmax(400px, 50%)
minmax(50%, min-content)
minmax(300px, max-content)
minmax(200px, auto)

/* <inflexible-breadth>, <fixed-breadth> values */
minmax(400px, 50%)
minmax(30%, 300px)
minmax(min-content, 200px)
minmax(max-content, 200px)
minmax(auto, 300px)
```

A function taking two parameters, _min_ and _max_.

Each parameter can be a `<length>`, a `<percentage>` or one of the keyword values `max-content`, `min-content`, or `auto`.

The second parameter _max_ also accepts [&lt;flex&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/flex_value) values. (this `fr` units can only be used for _max_, and are invalid for _min_.)

If _max_ < _min_, then _max_ is ignored and `minmax(min,max)` is treated as _min_.

### Values

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : A non-negative length.
- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : A non-negative percentage relative to the inline size of the grid container in column grid tracks, and the block size of the grid container in row grid tracks. If the size of the grid container depends on the size of its tracks, then the `<percentage>` must be treated as `auto`. The [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) may adjust the intrinsic size contributions of the track to the size of the grid container and increase the final size of the track by the minimum amount that would result in honoring the percentage.
- [&lt;flex&gt;](Web-CSS-Reference-Properties-flex--8a44a2eb92.md)
  - : A non-negative dimension with the unit `fr` specifying the track's flex factor. Each `<flex>`-sized track takes a share of the remaining space in proportion to its flex factor.
- [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content)
  - : Represents the largest max-content contribution of the grid items occupying the grid track.
- [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content)
  - : Represents the largest min-content contribution of the grid items occupying the grid track.
- `auto`
  - : As `min`, it represents the largest minimum size (as specified by [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md)/[min-height](Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md)) of the grid items occupying the grid track.
    As `max`, it is identical to `max-content`. However, unlike `max-content`, it allows expansion of the track by the [align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md) and [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md) property values like `normal` and `stretch`.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/minmax)

### CSS properties

`minmax()` function can be used within:

- [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md)
- [grid-template-rows](Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md)
- [grid-auto-columns](Web-CSS-Reference-Properties-grid-auto-columns--1bf52612b3.md)
- [grid-auto-rows](Web-CSS-Reference-Properties-grid-auto-rows--e78637bb00.md)

## Examples

### CSS

```css
#container {
  display: grid;
  grid-template-columns: minmax(min-content, 300px) minmax(200px, 1fr) 150px;
  grid-gap: 5px;
  box-sizing: border-box;
  height: 200px;
  width: 100%;
  background-color: #8cffa0;
  padding: 10px;
}

#container > div {
  background-color: #8ca0ff;
  padding: 5px;
}
```

### HTML

```html
<div id="container">
  <div>Item as wide as the content, but at most 300 pixels.</div>
  <div>Item with flexible width but a minimum of 200 pixels.</div>
  <div>Inflexible item of 150 pixels width.</div>
</div>
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/minmax)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/minmax)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/minmax)

## See also

- [Basic concepts of grid layout: track sizing with minmax()](Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md)
- [CSS grids, logical values and writing modes](Web-CSS-Guides-Grid_layout-Logical_values_and_writing_modes--d956d1d2cc.md)
- Video: [Introducing minmax()](https://gridbyexample.com/video/series-minmax/)
