---
title: MDN — Gutters
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Gutters
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6644a1a7eaa1757c89b8b0cf441095ddc346a48e34c5a1e454edaa0d0a9191c1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 230
---

# MDN — Gutters

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Grid Tracks](Glossary-Grid_Tracks--fe2e08a77c.md) · [CSS box alignment](../web-css/Web-CSS-Guides-Box_alignment--002ccb327f.md) · [CSS flexible box layout](../web-css/Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) · [CSS grid layout](../web-css/Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) · [Basic concepts of grid layout](../web-css/Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md) · [CSS multi-column layout](../web-css/Web-CSS-Guides-Multicol_layout--8f627d03da.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Gutters) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/gutters/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/gutters/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Gutters** or _alleys_ are spacing between content [tracks](Glossary-Grid_Tracks--fe2e08a77c.md). These can be created in [CSS grid layout](../web-css/Web-CSS-Guides-Grid_layout--4bc4fb2e41.md), [flex layout](../web-css/Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md), and [multi-column layout](../web-css/Web-CSS-Guides-Multicol_layout--8f627d03da.md) using the [column-gap](../web-css/Web-CSS-Reference-Properties-column-gap--aabc9e1304.md), [row-gap](../web-css/Web-CSS-Reference-Properties-row-gap--00c22a8680.md), or [gap](../web-css/Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) properties.

## Example

In the example below we have a three-column and two-row track grid, with `20px` gaps between both column tracks and row tracks.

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
  background-color: #fff8f8;
  padding: 1em;
  color: #d9480f;
}
```

```css
.wrapper {
  display: grid;
  grid-template-columns: repeat(3, 1.2fr);
  grid-auto-rows: 45%;
  column-gap: 20px;
  row-gap: 20px;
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Glossary/Gutters)

In terms of grid sizing, gaps act as if they were a regular grid track however nothing can be placed into the gap. The gap acts as if the grid line at that location has gained extra size, so any grid item placed after that line begins at the end of the gap.

The `row-gap` and `column-gap` properties are not the only things that can cause tracks to space out. Margins, padding, or the use of the space distribution properties in [CSS box alignment](../web-css/Web-CSS-Guides-Box_alignment--002ccb327f.md) can all contribute to the visible gap – therefore the `row-gap` and `column-gap` properties should not be seen as equal to the "gutter size" unless you know that your design has not introduced any additional space with one of these methods.

## See also

- [CSS grid layout](../web-css/Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md)
- Property reference
  - [column-gap](../web-css/Web-CSS-Reference-Properties-column-gap--aabc9e1304.md)
  - [row-gap](../web-css/Web-CSS-Reference-Properties-row-gap--00c22a8680.md)
  - [gap](../web-css/Web-CSS-Reference-Properties-gap--19bf0cc7a8.md)

- [Definition of gutters](https://drafts.csswg.org/css-grid/#gutters) in the CSS grid layout specification
