---
title: MDN — Grid lines
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Grid_Lines
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8593daeca038c72c448c972abdeb16afd6f4a9a90207d1ad45497a68e9216bd5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 340
---

# MDN — Grid lines

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS grid layout](../web-css/Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) · [Basic concepts of grid layout](../web-css/Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md) · [Grid layout using line-based placement](../web-css/Web-CSS-Guides-Grid_layout-Line-based_placement--5d70959501.md) · [Grids, logical values, and writing modes](../web-css/Web-CSS-Guides-Grid_layout-Logical_values_and_writing_modes--d956d1d2cc.md) · [Layout using named grid lines](../web-css/Web-CSS-Guides-Grid_layout-Named_grid_lines--103c613951.md) · [CSS writing modes](../web-css/Web-CSS-Guides-Writing_modes--02f6b2e351.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Grid_Lines) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/grid_lines/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/grid_lines/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Grid lines** are created anytime you use a [CSS grid layout](../web-css/Web-CSS-Guides-Grid_layout--4bc4fb2e41.md).

## Example

In the following example there is a grid with three column tracks and two row tracks. This gives us 4 column lines and 3 row lines.

```css hidden
* {
  box-sizing: border-box;
}

.wrapper {
  border: 2px solid #f76707;
  border-radius: 5px;
  background-color: #fff4e6;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  grid-template-rows: repeat(3, 100px);
}

.wrapper > div {
  border: 2px solid #ffa94d;
  border-radius: 5px;
  background-color: #ffd8a8;
  padding: 1em;
  color: #d9480f;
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

```css
.wrapper {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  grid-template-rows: 100px 100px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Glossary/Grid_Lines)

Lines can be addressed using their line number. In a left-to-right language such as English, column line 1 will be on the left of the grid, row line 1 on the top. Lines numbers respect the [writing mode](../web-css/Web-CSS-Guides-Writing_modes--02f6b2e351.md) of the document and so in a right-to-left language for example, column line 1 will be on the right of the grid. The image below shows the line numbers of the grid, assuming the language is left-to-right.

[Source image: Diagram showing the grid with lines numbered.](https://developer.mozilla.org/en-US/docs/Glossary/Grid_Lines/1_diagram_numbered_grid_lines.png)

Lines are also created in the _implicit grid_ when implicit tracks are created to hold content positioned outside of the _explicit grid_, however these lines cannot be addressed by a number.

## Placing items onto the grid by line number

Having created a grid, you can place items onto the grid by line number. In the following example the item is positioned from column line 1 to column line 3, and from row line 1 to row line 3.

```css hidden
* {
  box-sizing: border-box;
}

.wrapper {
  border: 2px solid #f76707;
  border-radius: 5px;
  background-color: #fff4e6;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  grid-template-rows: repeat(3, 100px);
}

.wrapper > div {
  border: 2px solid #ffa94d;
  border-radius: 5px;
  background-color: #ffd8a8;
  padding: 1em;
  color: #d9480f;
}
```

```html
<div class="wrapper">
  <div class="item">Item</div>
</div>
```

```css
.wrapper {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  grid-template-rows: 100px 100px;
}
.item {
  grid-column-start: 1;
  grid-column-end: 3;
  grid-row-start: 1;
  grid-row-end: 3;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Glossary/Grid_Lines)

## Naming lines

The lines created in the _explicit grid_ can be named, by adding the name in square brackets before or after the track sizing information. When placing an item, you can then use these names instead of the line number, as demonstrated below.

```css hidden
* {
  box-sizing: border-box;
}

.wrapper {
  border: 2px solid #f76707;
  border-radius: 5px;
  background-color: #fff4e6;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  grid-template-rows: repeat(3, 100px);
}

.wrapper > div {
  border: 2px solid #ffa94d;
  border-radius: 5px;
  background-color: #ffd8a8;
  padding: 1em;
  color: #d9480f;
}
```

```html
<div class="wrapper">
  <div class="item">Item</div>
</div>
```

```css
.wrapper {
  display: grid;
  grid-template-columns: [col1-start] 1fr [col2-start] 1fr [col3-start] 1fr [cols-end];
  grid-template-rows: [row1-start] 100px [row2-start] 100px [rows-end];
}
.item {
  grid-column-start: col1-start;
  grid-column-end: col3-start;
  grid-row-start: row1-start;
  grid-row-end: rows-end;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Glossary/Grid_Lines)

## See also

### Property reference

- [grid-template-columns](../web-css/Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md)
- [grid-template-rows](../web-css/Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md)
- [grid-column-start](../web-css/Web-CSS-Reference-Properties-grid-column-start--45b1abf320.md)
- [grid-column-end](../web-css/Web-CSS-Reference-Properties-grid-column-end--14733aaa87.md)
- [grid-column](../web-css/Web-CSS-Reference-Properties-grid-column--82eff410d2.md)
- [grid-row-start](../web-css/Web-CSS-Reference-Properties-grid-row-start--c1cf39fa51.md)
- [grid-row-end](../web-css/Web-CSS-Reference-Properties-grid-row-end--46fc20b11e.md)
- [grid-row](../web-css/Web-CSS-Reference-Properties-grid-row--9323df9494.md)

### Further reading

- CSS grid layout guides:
  - [Basic concepts of grid layout](../web-css/Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md)
  - [Line-based placement with CSS grid](../web-css/Web-CSS-Guides-Grid_layout-Line-based_placement--5d70959501.md)
  - [Layout using named grid lines](../web-css/Web-CSS-Guides-Grid_layout-Named_grid_lines--103c613951.md)
  - [CSS grids, logical values and writing modes](../web-css/Web-CSS-Guides-Grid_layout-Logical_values_and_writing_modes--d956d1d2cc.md)
- [Definition of grid lines in the CSS grid layout specification](https://drafts.csswg.org/css-grid/#grid-line-concept)
