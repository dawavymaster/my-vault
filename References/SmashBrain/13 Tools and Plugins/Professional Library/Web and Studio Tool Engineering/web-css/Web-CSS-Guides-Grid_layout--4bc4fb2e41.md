---
title: MDN — CSS grid layout
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 07bb587e6923a7ade1fb3b31c510313cd83a6e83bb61aa5cc34a65d2ca76cd41
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 682
---

# MDN — CSS grid layout

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Grid](../glossary/Glossary-Grid--04d3072cad.md) · [Gutters](../glossary/Glossary-Gutters--6f65fe7c2f.md) · [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) · [Box alignment in grid layout](Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md) · [CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md) · [CSS display](Web-CSS-Guides-Display--e14f15843d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/grid_layout/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/grid_layout/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-grid/`

## Reference text

The **CSS grid layout** module excels at dividing a page into major regions or defining the relationship in terms of size, position, and layering between parts of a control built from HTML primitives.

Like tables, grid layout enables an author to align elements into columns and rows. However, many more layouts are either possible or easier with CSS grid than they were with tables. For example, a grid container's child elements could position themselves so they actually overlap and layer, similar to CSS positioned elements.

## Grid layout in action

The example shows a three-column track grid with new rows created at a minimum of 100 pixels and a maximum of auto. Items have been placed onto the grid using line-based placement.

```html hidden
<div class="wrapper">
  <div class="one">One</div>
  <div class="two">Two</div>
  <div class="three">Three</div>
  <div class="four">Four</div>
  <div class="five">Five</div>
  <div class="six">Six</div>
</div>
```

```css hidden
* {
  box-sizing: border-box;
}
.wrapper {
  max-width: 940px;
  margin: 0 auto;
}
.wrapper > div {
  border: 2px solid rgb(233 171 88);
  border-radius: 5px;
  background-color: rgb(233 171 88 / 50%);
  padding: 1em;
  color: #d9480f;
}
.wrapper {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 10px;
  grid-auto-rows: minmax(100px, auto);
}
.one {
  grid-column: 1 / 3;
  grid-row: 1;
}
.two {
  grid-column: 2 / 4;
  grid-row: 1 / 3;
}
.three {
  grid-column: 1;
  grid-row: 2 / 5;
}
.four {
  grid-column: 3;
  grid-row: 3;
}
.five {
  grid-column: 2;
  grid-row: 4;
}
.six {
  grid-column: 3;
  grid-row: 4;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout)

This sample animation uses [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display), [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md), [grid-template-rows](Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md), and [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) to create the grid, and [grid-column](Web-CSS-Reference-Properties-grid-column--82eff410d2.md) and [grid-row](Web-CSS-Reference-Properties-grid-row--9323df9494.md) to position items within the grid. To view and edit the HTML and CSS used, click the 'Play' at the top right of the example.

## Reference

### Properties

- [grid-auto-columns](Web-CSS-Reference-Properties-grid-auto-columns--1bf52612b3.md)
- [grid-auto-flow](Web-CSS-Reference-Properties-grid-auto-flow--b7e516be9e.md)
- [grid-auto-rows](Web-CSS-Reference-Properties-grid-auto-rows--e78637bb00.md)
- [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md)
- [grid-template-rows](Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md)
- [grid-template-areas](Web-CSS-Reference-Properties-grid-template-areas--1b430f56fa.md)
- [grid-template](Web-CSS-Reference-Properties-grid-template--fb3ffd70f2.md) shorthand
- [grid](Web-CSS-Reference-Properties-grid--92e48df561.md) shorthand
- [grid-column-start](Web-CSS-Reference-Properties-grid-column-start--45b1abf320.md)
- [grid-column-end](Web-CSS-Reference-Properties-grid-column-end--14733aaa87.md)
- [grid-column](Web-CSS-Reference-Properties-grid-column--82eff410d2.md) shorthand
- [grid-row-start](Web-CSS-Reference-Properties-grid-row-start--c1cf39fa51.md)
- [grid-row-end](Web-CSS-Reference-Properties-grid-row-end--46fc20b11e.md)
- [grid-row](Web-CSS-Reference-Properties-grid-row--9323df9494.md) shorthand
- [grid-area](Web-CSS-Reference-Properties-grid-area--189e2de461.md) shorthand

### Functions

- [repeat()](Web-CSS-Reference-Values-repeat--02dbf3c344.md)
- [minmax()](Web-CSS-Reference-Values-minmax--532afaf700.md)
- [fit-content()](Web-CSS-Reference-Values-fit-content--7f44424aeb.md)

### Data types and values

- [&lt;flex&gt;](Web-CSS-Reference-Properties-flex--8a44a2eb92.md) (`fr` unit)

### Terms and glossary definitions

- [Grid](../glossary/Glossary-Grid--04d3072cad.md)
- [Grid areas](https://developer.mozilla.org/en-US/docs/Glossary/Grid%20areas)
- [Grid axis](https://developer.mozilla.org/en-US/docs/Glossary/Grid%20axis)
- [Grid cell](https://developer.mozilla.org/en-US/docs/Glossary/Grid%20cell)
- [Grid column](https://developer.mozilla.org/en-US/docs/Glossary/Grid%20column)
- [Grid container](https://developer.mozilla.org/en-US/docs/Glossary/Grid%20container)
- [Grid lines](https://developer.mozilla.org/en-US/docs/Glossary/Grid%20lines)
- [Grid row](https://developer.mozilla.org/en-US/docs/Glossary/Grid%20row)
- [Grid tracks](https://developer.mozilla.org/en-US/docs/Glossary/Grid%20tracks)
- [Gutters](../glossary/Glossary-Gutters--6f65fe7c2f.md)

## Guides

- [Basic concepts of grid layout](Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md)
  - : An overview of the various features provided in the CSS grid layout module.

- [Relationship of grid layout with other layout methods](Web-CSS-Guides-Grid_layout-Relationship_with_other_layout_methods--abbe281e58.md)
  - : How grid layout fits together with other CSS features including flexbox, absolutely positioned elements, and `display: contents`.

- [Grid layout using line-based placement](Web-CSS-Guides-Grid_layout-Line-based_placement--5d70959501.md)
  - : Grid lines and how to position items against those lines, including the `grid-area` properties, negative line numbers, spanning multiple cells, and creating grid gutters.

- [Grid template areas](Web-CSS-Guides-Grid_layout-Grid_template_areas--a5bc110bc2.md)
  - : Placing grid items using named template areas.

- [Grid layout using named grid lines](Web-CSS-Guides-Grid_layout-Named_grid_lines--103c613951.md)
  - : Combining names and track sizes; placing grid items by defining named grid lines and template areas.

- [Auto-placement in grid layout](Web-CSS-Guides-Grid_layout-Auto-placement--906bf64cee.md)
  - : How grid positions items that don't have any placement properties declared.

- [Aligning items in CSS grid layout](Web-CSS-Guides-Grid_layout-Box_alignment--e046ba9b0f.md)
  - : Aligning, justifying, and centering grid items along the two axes of a grid layout.

- [Grids, logical values, and writing modes](Web-CSS-Guides-Grid_layout-Logical_values_and_writing_modes--d956d1d2cc.md)
  - : A look at the interaction between CSS grid layout, box alignment and writing modes, along with CSS logical and physical properties and values.

- [Grid layout and accessibility](Web-CSS-Guides-Grid_layout-Accessibility--0d19cf0837.md)
  - : A look at how CSS grid layout can both help and harm accessibility.

- [Realizing common layouts using grids](Web-CSS-Guides-Grid_layout-Common_grid_layouts--7ba831bacf.md)
  - : A few different layouts demonstrating different techniques you can use when designing with CSS grid layouts, including using [grid-template-areas](Web-CSS-Reference-Properties-grid-template-areas--1b430f56fa.md), a 12-column flexible grid system, and a product listing using auto-placement.

- [Subgrid](Web-CSS-Guides-Grid_layout-Subgrid--57d37fe9d2.md)
  - : What subgrid does with use cases and design patterns that subgrid solves.

- [Grid lanes layout](Web-CSS-Guides-Grid_layout-Grid_lanes--496411b92f.md)
  - : Details what grid lanes layout is and how to use it.

- [Box alignment in CSS grid layout](Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md)
  - : How box alignment works in the context of grid layout.

- [Defining CSS gaps](Web-CSS-Guides-Gaps-Defining_gaps--22b608974f.md)
  - : Understanding and defining gaps in grid, flexbox, and multi-column layouts, including how percentage values are resolved.

## Related features

[CSS display](Web-CSS-Guides-Display--e14f15843d.md) module

- [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display)
- [order](Web-CSS-Reference-Properties-order--b618d756a5.md)

[CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) module

- [align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md)
- [align-items](Web-CSS-Reference-Properties-align-items--a05351cdc5.md)
- [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md)
- [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md)
- [justify-items](Web-CSS-Reference-Properties-justify-items--8fca263948.md)
- [justify-self](Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md)
- [place-content](Web-CSS-Reference-Properties-place-content--93cf09b7e3.md)
- [place-items](Web-CSS-Reference-Properties-place-items--619692e255.md)
- [place-self](Web-CSS-Reference-Properties-place-self--9d3a18c4c8.md)

[CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) module

- [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) shorthand
  - [column-gap](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md)
  - [row-gap](Web-CSS-Reference-Properties-row-gap--00c22a8680.md)
- [rule](Web-CSS-Reference-Properties-rule--b36613b631.md) shorthand
  - [column-rule](Web-CSS-Reference-Properties-column-rule--fa88431bb7.md)
  - [row-rule](Web-CSS-Reference-Properties-row-rule--66d6bf476d.md)
- [rule-break](Web-CSS-Reference-Properties-rule-break--d88abf6b69.md)
- [rule-color](Web-CSS-Reference-Properties-rule-color--812e428170.md)
- [rule-inset](https://developer.mozilla.org/en-US/docs/Web/CSS/rule-inset)
- [rule-overlap](Web-CSS-Reference-Properties-rule-overlap--859db67066.md)
- [rule-style](Web-CSS-Reference-Properties-rule-style--8d52ab36b7.md)
- [rule-visibility-items](Web-CSS-Reference-Properties-rule-visibility-items--8e540a1228.md)
- [rule-width](Web-CSS-Reference-Properties-rule-width--c4751ddb34.md)

[CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md) module

- [aspect-ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/aspect-ratio)
- [box-sizing](Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md)
- [height](Web-CSS-Reference-Properties-height--40f535d07f.md)
- [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md)
- [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md)
- [min-height](Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md)
- [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md)
- [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md)
- [ratio](Web-CSS-Reference-Values-ratio--554db1b43f.md) data type
- [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content) value
- [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content) value
- [fit-content](Web-CSS-Reference-Values-fit-content--7f44424aeb.md) value
- [fit-content()](Web-CSS-Reference-Values-fit-content--7f44424aeb.md) function

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout)

## See also

- [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) module
- [CSS display](Web-CSS-Guides-Display--e14f15843d.md) module
- [Grid by example](https://gridbyexample.com/)
- [CSS grid reference](https://tympanus.net/codrops/css_reference/grid/) via Codrops
- [Firefox DevTools: grid inspector](https://firefox-source-docs.mozilla.org/devtools-user/page_inspector/how_to/examine_grid_layouts/index.html)
- [CSS grid playground](https://mozilladevelopers.github.io/playground/css-grid/)
- [CSS grid garden](https://cssgridgarden.com/) - A game for learning CSS grid
