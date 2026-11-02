---
title: MDN — `grid-auto-columns` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-auto-columns
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f9e4c2df6762a208363f1d70bff2ace3194b8ba2027a15c79383734bc0e24b7e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 448
---

# MDN — `grid-auto-columns` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Grid](../glossary/Glossary-Grid--04d3072cad.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Auto-placement in grid layout](Web-CSS-Guides-Grid_layout-Auto-placement--906bf64cee.md) · [`align-content` CSS property](Web-CSS-Reference-Properties-align-content--fd25c475d6.md) · [`flex` CSS property](Web-CSS-Reference-Properties-flex--8a44a2eb92.md) · [`grid` CSS property](Web-CSS-Reference-Properties-grid--92e48df561.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-auto-columns) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/grid-auto-columns/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/grid-auto-columns/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.grid-auto-columns`

## Reference text

The **`grid-auto-columns`** [CSS](Web-CSS--2f6ea8623d.md) property specifies the size of an implicitly-created grid column [track](https://developer.mozilla.org/en-US/docs/Glossary/grid%20tracks) or pattern of tracks.

If a grid item is positioned into a column that is not explicitly sized by [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md), implicit [grid](../glossary/Glossary-Grid--04d3072cad.md) tracks are created to hold it. This can happen either by explicitly positioning into a column that is out of range, or by the auto-placement algorithm creating additional columns.

[MDN InteractiveExample — CSS Demo: grid-auto-columns](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-auto-columns)

```css interactive-example-choice
grid-auto-columns: auto;
```

```css interactive-example-choice
grid-auto-columns: 1fr;
```

```css interactive-example-choice
grid-auto-columns: min-content;
```

```css interactive-example-choice
grid-auto-columns: minmax(10px, auto);
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="example-container">
    <div class="transition-all" id="example-element">
      <div>One</div>
      <div>Two</div>
      <div>Three</div>
      <div>Four</div>
      <div></div>
    </div>
  </div>
</section>
```

```css interactive-example
#example-element {
  border: 1px solid #c5c5c5;
  display: grid;
  grid-auto-rows: 40px;
  grid-gap: 10px;
  width: 220px;
}

#example-element > div {
  background-color: rgb(0 0 255 / 0.2);
  border: 3px solid blue;
}

#example-element > div:nth-child(1) {
  grid-column: 1 / 3;
}

#example-element > div:nth-child(2) {
  grid-column: 2;
}
```

## Syntax

```css
/* Keyword values */
grid-auto-columns: min-content;
grid-auto-columns: max-content;
grid-auto-columns: auto;

/* <length> values */
grid-auto-columns: 100px;
grid-auto-columns: 20cm;
grid-auto-columns: 50vmax;

/* <percentage> values */
grid-auto-columns: 10%;
grid-auto-columns: 33.3%;

/* <flex> values */
grid-auto-columns: 0.5fr;
grid-auto-columns: 3fr;

/* minmax() values */
grid-auto-columns: minmax(100px, auto);
grid-auto-columns: minmax(max-content, 2fr);
grid-auto-columns: minmax(20%, 80vmax);

/* fit-content() values */
grid-auto-columns: fit-content(400px);
grid-auto-columns: fit-content(5cm);
grid-auto-columns: fit-content(20%);

/* multiple track-size values */
grid-auto-columns: min-content max-content auto;
grid-auto-columns: 100px 150px 390px;
grid-auto-columns: 10% 33.3%;
grid-auto-columns: 0.5fr 3fr 1fr;
grid-auto-columns: minmax(100px, auto) minmax(max-content, 2fr)
  minmax(20%, 80vmax);
grid-auto-columns: 100px minmax(100px, auto) 10% 0.5fr fit-content(400px);

/* Global values */
grid-auto-columns: inherit;
grid-auto-columns: initial;
grid-auto-columns: revert;
grid-auto-columns: revert-layer;
grid-auto-columns: unset;
```

### Values

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : Is a non-negative length.
- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : Is a non-negative [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) value relative to the block size of the grid container. If the block size of the grid container is indefinite, the percentage value is treated like `auto`.
- [&lt;flex&gt;](Web-CSS-Reference-Properties-flex--8a44a2eb92.md)
  - : Is a non-negative dimension with the unit `fr` specifying the track's flex factor. Each `<flex>`-sized track takes a share of the remaining space in proportion to its flex factor.

    When appearing outside a `minmax()` notation, it implies an automatic minimum (i.e., `minmax(auto, <flex>)`).

- [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content)
  - : Is a keyword representing the largest maximal content contribution of the grid items occupying the grid track.
- [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content)
  - : Is a keyword representing the largest minimal content contribution of the grid items occupying the grid track.
- [minmax(min, max)](Web-CSS-Reference-Values-minmax--532afaf700.md)
  - : Is a functional notation that defines a size range greater than or equal to _min_ and less than or equal to _max_. If _max_ is smaller than _min_, then _max_ is ignored and the function is treated as _min_. As a maximum, a `<flex>` value sets the track's flex factor. As a minimum, it is treated as zero (or minimal content, if the grid container is sized under a minimal content constraint).
- [fit-content( \[ &lt;length&gt; | &lt;percentage&gt; \] )](Web-CSS-Reference-Values-fit-content_function--14d7c2dd14.md)
  - : Represents the formula `min(max-content, max(auto, argument))`, which is calculated similar to `auto` (i.e., `minmax(auto, max-content)`), except that the track size is clamped at _argument_ if it is greater than the `auto` minimum.
- `auto`
  - : As a maximum represents the largest [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content) size of the items in that track.

    As a minimum represents the largest minimum size of items in that track (specified by the [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md)/[min-height](Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md) of the items). This is often, though not always, the [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content) size.

    If used outside of [minmax()](Web-CSS-Reference-Values-minmax--532afaf700.md) notation, `auto` represents the range between the minimum and maximum described above. This behaves similarly to `minmax(min-content,max-content)` in most cases.

    > [!NOTE]
    > `auto` track sizes (and only `auto` track sizes) can be stretched by the [align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md) and [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md) properties. Therefore by default, an `auto` sized track will take up any remaining space in the grid container.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-auto-columns)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-auto-columns)

## Examples

### Setting grid column size

#### HTML

```html
<div id="grid">
  <div id="item1"></div>
  <div id="item2"></div>
  <div id="item3"></div>
</div>
```

#### CSS

```css
#grid {
  height: 100px;
  display: grid;
  grid-template-areas: "a a";
  gap: 10px;
  grid-auto-columns: 200px;
}

#grid > div {
  background-color: lime;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-auto-columns)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-auto-columns)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-auto-columns)

## See also

- [grid-auto-rows](Web-CSS-Reference-Properties-grid-auto-rows--e78637bb00.md)
- [grid-auto-flow](Web-CSS-Reference-Properties-grid-auto-flow--b7e516be9e.md)
- [grid](Web-CSS-Reference-Properties-grid--92e48df561.md)
- [Auto-placement in grid layout: sizing rows in the implicit grid](Web-CSS-Guides-Grid_layout-Auto-placement--906bf64cee.md)
- Video: [Introducing grid auto-placement and order](https://gridbyexample.com/video/series-auto-placement-order/)
