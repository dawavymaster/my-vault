---
title: MDN — Grid areas
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Grid_Areas
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c8ec3badb8cc4204086b35ee624a9e8b6f4455f11d741ce63c167a04547c414c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 171
---

# MDN — Grid areas

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Basic concepts of grid layout](../web-css/Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md) · [Grid template areas](../web-css/Web-CSS-Guides-Grid_layout-Grid_template_areas--a5bc110bc2.md) · [Grid layout using line-based placement](../web-css/Web-CSS-Guides-Grid_layout-Line-based_placement--5d70959501.md) · [`grid-area` CSS property](../web-css/Web-CSS-Reference-Properties-grid-area--189e2de461.md) · [`grid-auto-columns` CSS property](../web-css/Web-CSS-Reference-Properties-grid-auto-columns--1bf52612b3.md) · [`grid-auto-rows` CSS property](../web-css/Web-CSS-Reference-Properties-grid-auto-rows--e78637bb00.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Grid_Areas) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/grid_areas/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/grid_areas/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **grid area** is one or more [grid cells](https://developer.mozilla.org/en-US/docs/Glossary/grid%20cell) that make up a rectangular area on the grid. Grid areas are created when you place an item using [line-based placement](../web-css/Web-CSS-Guides-Grid_layout-Line-based_placement--5d70959501.md) or when defining areas using [named grid areas](../web-css/Web-CSS-Guides-Grid_layout-Grid_template_areas--a5bc110bc2.md).

[Source image: Image showing a highlighted grid area](https://developer.mozilla.org/en-US/docs/Glossary/Grid_Areas/1_grid_area.png)

Grid areas _must_ be rectangular in nature; it is not possible to create, for example, a T- or L-shaped grid area.

## Example

In the example below I have a grid container with two grid items. I have named these with the [grid-area](../web-css/Web-CSS-Reference-Properties-grid-area--189e2de461.md) property and then laid them out on the grid using [grid-template-areas](../web-css/Web-CSS-Reference-Properties-grid-template-areas--1b430f56fa.md). This creates two grid areas, one covering four grid cells, the other two.

```css hidden
* {
  box-sizing: border-box;
}

.wrapper {
  border: 2px solid #f76707;
  border-radius: 5px;
  background-color: #fff4e6;
}

.wrapper > div {
  border: 2px solid #ffa94d;
  border-radius: 5px;
  background-color: #ffd8a8;
  padding: 1em;
  color: #d9480f;
}
```

```css
.wrapper {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  grid-template-rows: 100px 100px;
  grid-template-areas:
    "a a b"
    "a a b";
}
.item1 {
  grid-area: a;
}
.item2 {
  grid-area: b;
}
```

```html
<div class="wrapper">
  <div class="item1">Item</div>
  <div class="item2">Item</div>
</div>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Glossary/Grid_Areas)

## See also

### Property reference

- [grid-template-columns](../web-css/Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md)
- [grid-template-rows](../web-css/Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md)
- [grid-auto-rows](../web-css/Web-CSS-Reference-Properties-grid-auto-rows--e78637bb00.md)
- [grid-auto-columns](../web-css/Web-CSS-Reference-Properties-grid-auto-columns--1bf52612b3.md)
- [grid-template-areas](../web-css/Web-CSS-Reference-Properties-grid-template-areas--1b430f56fa.md)
- [grid-area](../web-css/Web-CSS-Reference-Properties-grid-area--189e2de461.md)

### Further reading

- CSS grid layout Guide:
  - [Basic concepts of grid layout](../web-css/Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md)
  - [Grid template areas](../web-css/Web-CSS-Guides-Grid_layout-Grid_template_areas--a5bc110bc2.md)
- [Definition of grid areas in the CSS grid layout specification](https://drafts.csswg.org/css-grid/#grid-area-concept)
