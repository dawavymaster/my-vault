---
title: MDN — `fit-content()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/fit-content_function
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 35faf0dfd1a222035253d9e5b8704b8d2128a5c3ffabf211c3cd5acdf0870971
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 310
---

# MDN — `fit-content()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md) · [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) · [Grid template areas](Web-CSS-Guides-Grid_layout-Grid_template_areas--a5bc110bc2.md) · [Grid layout using line-based placement](Web-CSS-Guides-Grid_layout-Line-based_placement--5d70959501.md) · [`grid-auto-columns` CSS property](Web-CSS-Reference-Properties-grid-auto-columns--1bf52612b3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/fit-content_function) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/fit-content_function/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/fit-content_function/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `['css.properties.grid-template-columns.fit-content', 'css.properties.width.fit-content_function']`

## Reference text

The **`fit-content()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) clamps a given size to an available size according to the formula `min(maximum size, max(minimum size, argument))`.

It is distinct from the [fit-content](Web-CSS-Reference-Values-fit-content--7f44424aeb.md) keyword, which takes no argument and sizes a box based on its content within the available space.
Only `fit-content()` is valid in grid track sizing properties such as [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md).

[MDN InteractiveExample — CSS Demo: fit-content()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/fit-content_function)

```css interactive-example-choice
grid-template-columns: fit-content(8ch) fit-content(8ch) 1fr;
```

```css interactive-example-choice
grid-template-columns: fit-content(100px) fit-content(100px) 1fr;
```

```css interactive-example-choice
grid-template-columns: fit-content(40%) fit-content(40%) 1fr;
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

The function can be used as a track size in [CSS grid](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) properties, where the maximum size is defined by `max-content` and the minimum size by `auto`, which is calculated similar to `auto` (i.e., [`minmax(auto, max-content)`](Web-CSS-Reference-Values-minmax--532afaf700.md)), except that the track size is clamped at _argument_ if it is greater than the `auto` minimum.

See the [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) page for more information on the `max-content` and `auto` keywords.

The `fit-content()` function can also be used as laid out box size for [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), [height](Web-CSS-Reference-Properties-height--40f535d07f.md), [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md), [min-height](Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md), [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md) and [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md), where the maximum and minimum sizes refer to the content size.

## Syntax

```css
/* <length> values */
fit-content(200px)
fit-content(5cm)
fit-content(30vw)
fit-content(100ch)

/* <percentage> value */
fit-content(40%)
```

### Values

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : An absolute length.
- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : A percentage relative to the available space in the given axis.

    In grid properties it is relative to the inline size of the grid container in column tracks and to the block size of the grid container for row tracks. Otherwise it is relative to the available inline size or block size of the laid out box depending on the writing mode.

## Formal syntax

[MDN CSSSyntax — fit-content](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/fit-content_function)

## Examples

### Sizing grid columns with fit-content

#### HTML

```html
<div id="container">
  <div>Item as wide as the content.</div>
  <div>
    Item with more text in it. Because the contents of it are wider than the
    maximum width, it is clamped at 300 pixels.
  </div>
  <div>Flexible item</div>
</div>
```

#### CSS

```css
#container {
  display: grid;
  grid-template-columns: fit-content(300px) fit-content(300px) 1fr;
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

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/fit-content_function)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/fit-content_function)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/fit-content_function)

## See also

- [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content) keyterm
- [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content) keyterm
- [CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md) module
- [grid-template](Web-CSS-Reference-Properties-grid-template--fb3ffd70f2.md)
- [grid-template-rows](Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md)
- [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md)
- [grid-template-areas](Web-CSS-Reference-Properties-grid-template-areas--1b430f56fa.md)
- [grid-auto-columns](Web-CSS-Reference-Properties-grid-auto-columns--1bf52612b3.md)
- [grid-auto-rows](Web-CSS-Reference-Properties-grid-auto-rows--e78637bb00.md)
- [grid-auto-flow](Web-CSS-Reference-Properties-grid-auto-flow--b7e516be9e.md)
- [fit-content](Web-CSS-Reference-Values-fit-content--7f44424aeb.md) keyterm
- [Line-based placement with CSS grid](Web-CSS-Guides-Grid_layout-Line-based_placement--5d70959501.md)
- [Grid template areas: grid definition shorthands](Web-CSS-Guides-Grid_layout-Grid_template_areas--a5bc110bc2.md)
