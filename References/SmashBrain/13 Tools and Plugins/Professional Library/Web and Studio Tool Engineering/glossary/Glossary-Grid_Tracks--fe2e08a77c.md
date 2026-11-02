---
title: MDN — Grid Tracks
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Grid_Tracks
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7c1c5791bbca4841ae368e6dff6b4176f2b52416d8f596b44e90ba683e5a75a3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 216
---

# MDN — Grid Tracks

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Basic concepts of grid layout](../web-css/Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md) · [`grid` CSS property](../web-css/Web-CSS-Reference-Properties-grid--92e48df561.md) · [`grid-auto-columns` CSS property](../web-css/Web-CSS-Reference-Properties-grid-auto-columns--1bf52612b3.md) · [`grid-auto-rows` CSS property](../web-css/Web-CSS-Reference-Properties-grid-auto-rows--e78637bb00.md) · [`grid-template` CSS property](../web-css/Web-CSS-Reference-Properties-grid-template--fb3ffd70f2.md) · [`grid-template-columns` CSS property](../web-css/Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Grid_Tracks) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/grid_tracks/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/grid_tracks/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **grid track** is the space between two adjacent [grid lines](https://developer.mozilla.org/en-US/docs/Glossary/grid%20lines). They are defined in the _explicit grid_ by using the [grid-template-columns](../web-css/Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) and [grid-template-rows](../web-css/Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md) properties or the shorthand [grid](../web-css/Web-CSS-Reference-Properties-grid--92e48df561.md) or [grid-template](../web-css/Web-CSS-Reference-Properties-grid-template--fb3ffd70f2.md) properties. Tracks are also created in the _implicit grid_ by positioning a grid item outside of the tracks created in the explicit grid.

The image below shows the first row track on a grid.

[Source image: Diagram showing a grid track.](https://developer.mozilla.org/en-US/docs/Glossary/Grid_Tracks/1_grid_track.png)

## Track sizing in the explicit grid

When defining grid tracks using [grid-template-columns](../web-css/Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) and [grid-template-rows](../web-css/Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md) you may use any length unit, and also the flex unit, `fr` which indicates a portion of the available space in the grid container.

## Example

The example below demonstrates a grid with three column tracks, one of 200 pixels, the second of 1fr, the third of 3fr. Once the 200 pixels has been subtracted from the space available in the grid container, the remaining space is divided by 4. One part is given to column 2, 3 parts to column 3.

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
  grid-template-columns: 200px 1fr 3fr;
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Glossary/Grid_Tracks)

## Track sizing in the implicit grid

Tracks created in the implicit grid are auto-sized by default, however you can define a size for these tracks using the [grid-auto-rows](../web-css/Web-CSS-Reference-Properties-grid-auto-rows--e78637bb00.md) and [grid-auto-columns](../web-css/Web-CSS-Reference-Properties-grid-auto-columns--1bf52612b3.md) properties.

## See also

- [Basic concepts of grid layout](../web-css/Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md)
- [Definition of grid tracks in the CSS grid layout specification](https://drafts.csswg.org/css-grid/#grid-track-concept)
- Property reference
  - [grid-template-columns](../web-css/Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md)
  - [grid-template-rows](../web-css/Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md)
  - [grid](../web-css/Web-CSS-Reference-Properties-grid--92e48df561.md)
  - [grid-template](../web-css/Web-CSS-Reference-Properties-grid-template--fb3ffd70f2.md)
