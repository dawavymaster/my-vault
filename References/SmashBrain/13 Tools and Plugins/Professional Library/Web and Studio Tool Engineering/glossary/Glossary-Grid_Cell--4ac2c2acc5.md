---
title: MDN — Grid Cell
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Grid_Cell
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6a6a4cbff32651a6709152d60cc0b68eb0009929da9745b2ad93ac3fb1321201
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 165
---

# MDN — Grid Cell

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS grid layout](../web-css/Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) · [Basic concepts of grid layout](../web-css/Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md) · [`grid-auto-columns` CSS property](../web-css/Web-CSS-Reference-Properties-grid-auto-columns--1bf52612b3.md) · [`grid-auto-rows` CSS property](../web-css/Web-CSS-Reference-Properties-grid-auto-rows--e78637bb00.md) · [`grid-template-columns` CSS property](../web-css/Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) · [`grid-template-rows` CSS property](../web-css/Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Grid_Cell) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/grid_cell/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/grid_cell/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

In a [CSS grid layout](../web-css/Web-CSS-Guides-Grid_layout--4bc4fb2e41.md), a **grid cell** is the smallest unit you can have on your CSS grid. It is the space between four intersecting [grid lines](https://developer.mozilla.org/en-US/docs/Glossary/grid%20lines) and conceptually much like a table cell.

[Source image: Diagram showing an individual cell on the grid.](https://developer.mozilla.org/en-US/docs/Glossary/Grid_Cell/1_grid_cell.png)

If you do not place items using one of the grid placement methods, direct children of the grid container will be placed one into each individual grid cell by the auto-placement algorithm. Additional row or column [tracks](https://developer.mozilla.org/en-US/docs/Glossary/grid%20tracks) will be created to create enough cells to hold all items.

## Example

In the example we have created a three column track grid. The five items are placed into grid cells working along an initial row of three grid cells, then creating a new row for the remaining two.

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
  grid-auto-rows: 100px;
}
```

```html
<div class="wrapper">
  <div>One</div>
  <div>Two</div>
  <div>Three</div>
  <div>Four</div>
  <div>Five</div>
</div>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Glossary/Grid_Cell)

## See also

### Property reference

- [grid-template-columns](../web-css/Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md)
- [grid-template-rows](../web-css/Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md)
- [grid-auto-rows](../web-css/Web-CSS-Reference-Properties-grid-auto-rows--e78637bb00.md)
- [grid-auto-columns](../web-css/Web-CSS-Reference-Properties-grid-auto-columns--1bf52612b3.md)

### Further reading

- [Basic concepts of grid layout](../web-css/Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md)
- [Definition of grid cells in the CSS grid layout specification](https://drafts.csswg.org/css-grid/#grid-track-concept)
