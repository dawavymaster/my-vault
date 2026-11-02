---
title: MDN — `grid` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 11617f251f187bb04e952a809fbaf31b28662b89103ed21de208a567951bdb58
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 282
---

# MDN — `grid` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [Grid template areas](Web-CSS-Guides-Grid_layout-Grid_template_areas--a5bc110bc2.md) · [Grid layout using line-based placement](Web-CSS-Guides-Grid_layout-Line-based_placement--5d70959501.md) · [`grid-auto-columns` CSS property](Web-CSS-Reference-Properties-grid-auto-columns--1bf52612b3.md) · [`grid-auto-flow` CSS property](Web-CSS-Reference-Properties-grid-auto-flow--b7e516be9e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/grid/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/grid/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.grid`

## Reference text

The **`grid`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property sets all of the explicit and implicit grid properties in a single declaration.

Using `grid` you specify one axis using [grid-template-rows](Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md) or [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md), you then specify how content should auto-repeat in the other axis using the implicit grid properties: [grid-auto-rows](Web-CSS-Reference-Properties-grid-auto-rows--e78637bb00.md), [grid-auto-columns](Web-CSS-Reference-Properties-grid-auto-columns--1bf52612b3.md), and [grid-auto-flow](Web-CSS-Reference-Properties-grid-auto-flow--b7e516be9e.md).

[MDN InteractiveExample — CSS Demo: grid](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid)

```css interactive-example-choice
grid: auto-flow / 1fr 1fr 1fr;
```

```css interactive-example-choice
grid: auto-flow dense / 40px 40px 1fr;
```

```css interactive-example-choice
grid: repeat(3, 80px) / auto-flow;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="example-container">
    <div class="transition-all" id="example-element">
      <div>One</div>
      <div>Two</div>
      <div>Three</div>
    </div>
  </div>
</section>
```

```css interactive-example
#example-element {
  border: 1px solid #c5c5c5;
  display: grid;
  grid-gap: 10px;
  width: 200px;
}

#example-element :nth-child(1) {
  background-color: rgb(0 0 255 / 0.2);
  border: 3px solid blue;
}

#example-element :nth-child(2) {
  background-color: rgb(255 0 200 / 0.2);
  border: 3px solid rebeccapurple;
  grid-column: auto / span 3;
  grid-row: auto / span 2;
}

#example-element :nth-child(3) {
  background-color: rgb(94 255 0 / 0.2);
  border: 3px solid green;
  grid-column: auto / span 2;
}
```

> [!NOTE]
> The sub-properties you don't specify are set to their initial value, as normal for shorthands. Also, the gutter properties are NOT reset by this shorthand.

## Constituent properties

This property is a shorthand for the following CSS properties:

- [grid-auto-columns](Web-CSS-Reference-Properties-grid-auto-columns--1bf52612b3.md)
- [grid-auto-flow](Web-CSS-Reference-Properties-grid-auto-flow--b7e516be9e.md)
- [grid-auto-rows](Web-CSS-Reference-Properties-grid-auto-rows--e78637bb00.md)
- [grid-template-areas](Web-CSS-Reference-Properties-grid-template-areas--1b430f56fa.md)
- [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md)
- [grid-template-rows](Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md)

## Syntax

```css
/* <'grid-template'> values */
grid: none;
grid: "a" 100px "b" 1fr;
grid: [line-name1] "a" 100px [line-name2];
grid: "a" 200px "b" min-content;
grid: "a" minmax(100px, max-content) "b" 20%;
grid: 100px / 200px;
grid: minmax(400px, min-content) / repeat(auto-fill, 50px);

/* <'grid-template-rows'> /
   [ auto-flow && dense? ] <'grid-auto-columns'>? values */
grid: 200px / auto-flow;
grid: 30% / auto-flow dense;
grid: repeat(3, 200px) / auto-flow 300px;
grid: [line1] minmax(20em, max-content) / auto-flow dense 40%;

/* [ auto-flow && dense? ] <'grid-auto-rows'>? /
   <'grid-template-columns'> values */
grid: auto-flow / 200px;
grid: auto-flow dense / 30%;
grid: auto-flow 300px / repeat(3, 200px);
grid: auto-flow dense 40% / [line1] minmax(20em, max-content);

/* Global values */
grid: inherit;
grid: initial;
grid: revert;
grid: revert-layer;
grid: unset;
```

### Values

- `<'grid-template'>`
  - : Defines the [grid-template](Web-CSS-Reference-Properties-grid-template--fb3ffd70f2.md) including [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md), [grid-template-rows](Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md) and [grid-template-areas](Web-CSS-Reference-Properties-grid-template-areas--1b430f56fa.md).
- `<'grid-template-rows'> / [ auto-flow && dense? ] <'grid-auto-columns'>?`
  - : Sets up an auto-flow by setting the row tracks explicitly via the [grid-template-rows](Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md) property (and the [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) property to `none`) and specifying how to auto-repeat the column tracks via [grid-auto-columns](Web-CSS-Reference-Properties-grid-auto-columns--1bf52612b3.md) (and setting [grid-auto-rows](Web-CSS-Reference-Properties-grid-auto-rows--e78637bb00.md) to `auto`). [grid-auto-flow](Web-CSS-Reference-Properties-grid-auto-flow--b7e516be9e.md) is also set to `column` accordingly, with `dense` if it's specified.

    All other `grid` sub-properties are reset to their initial values.

- `[ auto-flow && dense? ] <'grid-auto-rows'>? / <'grid-template-columns'>`
  - : Sets up an auto-flow by setting the column tracks explicitly via the [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) property (and the [grid-template-rows](Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md) property to `none`) and specifying how to auto-repeat the row tracks via [grid-auto-rows](Web-CSS-Reference-Properties-grid-auto-rows--e78637bb00.md) (and setting [grid-auto-columns](Web-CSS-Reference-Properties-grid-auto-columns--1bf52612b3.md) to `auto`). [grid-auto-flow](Web-CSS-Reference-Properties-grid-auto-flow--b7e516be9e.md) is also set to `row` accordingly, with `dense` if it's specified.

    All other `grid` sub-properties are reset to their initial values.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid)

## Examples

### Creating a grid layout

#### HTML

```html
<div id="container">
  <div></div>
  <div></div>
  <div></div>
  <div></div>
  <div></div>
  <div></div>
  <div></div>
  <div></div>
</div>
```

#### CSS

```css
#container {
  display: grid;
  grid: repeat(2, 60px) / auto-flow 80px;
}

#container > div {
  background-color: #8ca0ff;
  width: 50px;
  height: 50px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid)

## See also

- [grid-template](Web-CSS-Reference-Properties-grid-template--fb3ffd70f2.md)
- [grid-template-rows](Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md)
- [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md)
- [grid-template-areas](Web-CSS-Reference-Properties-grid-template-areas--1b430f56fa.md)
- [grid-auto-columns](Web-CSS-Reference-Properties-grid-auto-columns--1bf52612b3.md)
- [grid-auto-rows](Web-CSS-Reference-Properties-grid-auto-rows--e78637bb00.md)
- [grid-auto-flow](Web-CSS-Reference-Properties-grid-auto-flow--b7e516be9e.md)
- [Line-based placement with CSS grid](Web-CSS-Guides-Grid_layout-Line-based_placement--5d70959501.md)
- [Grid template areas: grid definition shorthands](Web-CSS-Guides-Grid_layout-Grid_template_areas--a5bc110bc2.md)
