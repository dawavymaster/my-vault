---
title: MDN — `grid-template-rows` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-template-rows
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fd2e55da4924a1b795ec5dd686995740ce52d4eafafc8c1a8ddd5dea1edd03c1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 626
---

# MDN — `grid-template-rows` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Basic concepts of grid layout](Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md) · [Subgrid](Web-CSS-Guides-Grid_layout-Subgrid--57d37fe9d2.md) · [`align-content` CSS property](Web-CSS-Reference-Properties-align-content--fd25c475d6.md) · [`grid-auto-rows` CSS property](Web-CSS-Reference-Properties-grid-auto-rows--e78637bb00.md) · [`grid-template` CSS property](Web-CSS-Reference-Properties-grid-template--fb3ffd70f2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-template-rows) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/grid-template-rows/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/grid-template-rows/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.grid-template-rows`

## Reference text

The **`grid-template-rows`** [CSS](Web-CSS--2f6ea8623d.md) property defines the line names and track sizing functions of the [grid rows](https://developer.mozilla.org/en-US/docs/Glossary/grid_row).

[MDN InteractiveExample — CSS Demo: grid-template-rows](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-template-rows)

```css interactive-example-choice
grid-template-rows: auto;
```

```css interactive-example-choice
grid-template-rows: 40px 4em 40px;
```

```css interactive-example-choice
grid-template-rows: 1fr 2fr 1fr;
```

```css interactive-example-choice
grid-template-rows: 3ch auto minmax(10px, 60px);
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="example-container">
    <div class="transition-all" id="example-element">
      <div>One</div>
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
  grid-template-columns: 1fr 1fr;
  grid-gap: 10px;
  width: 200px;
}

#example-element > div {
  background-color: rgb(0 0 255 / 0.2);
  border: 3px solid blue;
}
```

## Syntax

```css
/* Keyword value */
grid-template-rows: none;

/* <track-list> values */
grid-template-rows: 100px 1fr;
grid-template-rows: [line-name] 100px;
grid-template-rows: [line-name1] 100px [line-name2 line-name3];
grid-template-rows: minmax(100px, 1fr);
grid-template-rows: fit-content(40%);
grid-template-rows: repeat(3, 200px);
grid-template-rows: subgrid;

/* <auto-track-list> values */
grid-template-rows: 200px repeat(auto-fill, 100px) 300px;
grid-template-rows:
  minmax(100px, max-content)
  repeat(auto-fill, 200px) 20%;
grid-template-rows:
  [line-name1] 100px [line-name2]
  repeat(auto-fit, [line-name3 line-name4] 300px)
  100px;
grid-template-rows:
  [line-name1 line-name2] 100px
  repeat(auto-fit, [line-name1] 300px) [line-name3];

/* Global values */
grid-template-rows: inherit;
grid-template-rows: initial;
grid-template-rows: revert;
grid-template-rows: revert-layer;
grid-template-rows: unset;
```

This property may be specified as:

- either the keyword value `none`
- or a `<track-list>` value
- or an `<auto-track-list>` value.

### Values

- `none`
  - : A keyword meaning that there is no explicit grid. Any rows will be implicitly generated and their size will be determined by the [grid-auto-rows](Web-CSS-Reference-Properties-grid-auto-rows--e78637bb00.md) property.
- `[line-name]`
  - : A [custom-ident](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) specifying a name for the line in that location. The ident may be any valid string other than the reserved words `span` and `auto`. Lines may have multiple names separated by a space inside the square brackets, for example `[line-name-a line-name-b]`.
- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : A non-negative length.
- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : A non-negative [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) value, relative to the block size of the grid container. If the size of the grid container depends on the size of its tracks, the browser treats the percentage as `auto` for the purpose of calculating the intrinsic size of the grid container. The percentage is then resolved against the resulting grid container size for laying out the grid and its items. The browser may adjust the intrinsic size contributions of the track to the size of the grid container and may increase the final size of the track by the minimum amount that would result in honoring the percentage.
- [&lt;flex&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/flex_value)
  - : A non-negative dimension with the unit `fr` specifying the track's flex factor. Each `<flex>`-sized track takes a share of the remaining space in proportion to its flex factor. When appearing outside a `minmax()` notation, it implies an automatic minimum (i.e., `minmax(auto, <flex>)`).
- [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content)
  - : A keyword representing the largest maximal content contribution of the grid items occupying the grid track.
- [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content)
  - : A keyword representing the largest minimal content contribution of the grid items occupying the grid track.
- [minmax(min, max)](Web-CSS-Reference-Values-minmax--532afaf700.md)
  - : A functional notation that defines a size range, greater than or equal to _min_, and less than or equal to _max_. If _max_ is smaller than _min_, then _max_ is ignored and the function is treated as _min_. As a maximum, a `<flex>` value sets the track's flex factor. It is invalid as a minimum.
- `auto`
  - : As a maximum value, it represents the largest [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content) size of the items in that track.

    As a minimum value, it represents the largest minimum size of items in that track (specified by the [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md)/[min-height](Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md) properties of the items). This often corresponds to the [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content) size, but not always.

    If used outside of [minmax()](Web-CSS-Reference-Values-minmax--532afaf700.md) notation, `auto` represents the range between the minimum and maximum values described above. In most cases, this behaves similarly to `minmax(min-content,max-content)`.

    > [!NOTE]
    > `auto` track sizes (and only `auto` track sizes) can be stretched by the [align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md) and [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md) properties. Therefore, by default, an `auto`-sized track will take up any remaining space in the grid container.

- [fit-content( \[ &lt;length&gt; | &lt;percentage&gt; \] )](Web-CSS-Reference-Values-fit-content_function--14d7c2dd14.md)
  - : Represents the formula `min(max-content, max(auto, argument))`, which is calculated similar to `auto` (i.e., `minmax(auto, max-content)`), except that the track size is clamped at _argument_ if it is greater than the `auto` minimum.
- [repeat( \[ &lt;positive-integer&gt; | auto-fill | auto-fit \] , &lt;track-list&gt; )](Web-CSS-Reference-Values-repeat--02dbf3c344.md)
  - : Represents a repeated fragment of the track list, allowing a large number of rows that exhibit a recurring pattern to be written in a more compact form.
- [`subgrid`](Web-CSS-Guides-Grid_layout-Subgrid--57d37fe9d2.md)
  - : Indicates that the grid will adopt the spanned portion of its parent grid in that axis. Rather than being specified explicitly, the sizes of the grid rows/columns will be taken from the parent grid's definition.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-template-rows)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-template-rows)

## Examples

### Specifying grid row sizes

#### HTML

```html
<div id="grid">
  <div id="areaA">A</div>
  <div id="areaB">B</div>
</div>
```

#### CSS

```css
#grid {
  display: grid;
  height: 100px;
  grid-template-rows: 30px 1fr;
}

#areaA {
  background-color: lime;
}

#areaB {
  background-color: yellow;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-template-rows)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-template-rows)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-template-rows)

## See also

- [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md)
- [grid-template-areas](Web-CSS-Reference-Properties-grid-template-areas--1b430f56fa.md)
- [grid-template](Web-CSS-Reference-Properties-grid-template--fb3ffd70f2.md)
- [Basic concepts of grid layout: grid tracks](Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md)
- Video: [Defining a grid](https://gridbyexample.com/video/series-define-a-grid/)
- [Subgrid](Web-CSS-Guides-Grid_layout-Subgrid--57d37fe9d2.md)
