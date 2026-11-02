---
title: MDN — Grid
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Grid
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d4eb9c767a4c61ad6c39bb65d0faad5e056a17d90218151bdb5a595dd19ba8b9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 158
---

# MDN — Grid

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Basic concepts of grid layout](../web-css/Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md) · [`grid` CSS property](../web-css/Web-CSS-Reference-Properties-grid--92e48df561.md) · [`grid-template` CSS property](../web-css/Web-CSS-Reference-Properties-grid-template--fb3ffd70f2.md) · [`grid-template-columns` CSS property](../web-css/Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) · [`grid-template-rows` CSS property](../web-css/Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Grid) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/grid/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/grid/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A _CSS grid_ is defined using the `grid` value of the [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property; you can define columns and rows on your grid using the [grid-template-rows](../web-css/Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md) and [grid-template-columns](../web-css/Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) properties.

The grid that you define using these properties is described as an _explicit grid_.

If you place content outside of this explicit grid, or if you are relying on auto-placement and the grid algorithm needs to create additional row or column [tracks](https://developer.mozilla.org/en-US/docs/Glossary/grid%20tracks) to hold [grid cells](https://developer.mozilla.org/en-US/docs/Glossary/grid%20cell), then extra tracks will be created in the implicit grid. The _implicit grid_ is the grid created automatically due to content being added outside of the tracks defined.

In the example below I have created an _explicit grid_ of three columns and two rows. The _third_ row on the grid is an _implicit grid_ row track, formed due to there being more than the six items which fill the explicit tracks.

## Example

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
  grid-template-columns: 1fr 1fr 1fr;
  grid-template-rows: 100px 100px;
}
```

```html
<div class="wrapper">
  <div>One</div>
  <div>Two</div>
  <div>Three</div>
  <div>Four</div>
  <div>Five</div>
  <div>Six</div>
  <div>Seven</div>
  <div>Eight</div>
</div>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Glossary/Grid)

## See also

- [Basic concepts of grid layout](../web-css/Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md)
- Property reference:
  - [grid-template-columns](../web-css/Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md)
  - [grid-template-rows](../web-css/Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md)
  - [grid](../web-css/Web-CSS-Reference-Properties-grid--92e48df561.md)
  - [grid-template](../web-css/Web-CSS-Reference-Properties-grid-template--fb3ffd70f2.md)
