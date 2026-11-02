---
title: MDN — `column-gap` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-gap
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 469014ba303bb2014bff0d69cf7dcfc00e70a0384f98f5a927e7127d92e04cfb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 784
---

# MDN — `column-gap` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Gutters](../glossary/Glossary-Gutters--6f65fe7c2f.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) · [CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) · [Defining CSS gaps](Web-CSS-Guides-Gaps-Defining_gaps--22b608974f.md) · [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-gap) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/column-gap/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/column-gap/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.column-gap`

## Reference text

The **`column-gap`** [CSS](Web-CSS--2f6ea8623d.md) property sets the size of the gap ([gutter](../glossary/Glossary-Gutters--6f65fe7c2f.md)) between an element's columns in multi-column, flexible box, and grid layouts.

[MDN InteractiveExample — CSS Demo: column-gap](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-gap)

```css interactive-example-choice
column-gap: 0;
```

```css interactive-example-choice
column-gap: 10%;
```

```css interactive-example-choice
column-gap: 1em;
```

```css interactive-example-choice
column-gap: 20px;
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
column-gap: normal;

/* <length-percentage> value */
column-gap: 3px;
column-gap: 2.5em;
column-gap: 3%;
column-gap: calc(3% - 6px);

/* <line-width> keyword value */
column-gap: thin;
column-gap: medium;
column-gap: thick;

/* Global values */
column-gap: inherit;
column-gap: initial;
column-gap: revert;
column-gap: revert-layer;
column-gap: unset;
```

### Values

This property is specified as a single value from the following list:

- `normal`
  - : For multi-column layout, sets the gap to `1em`; otherwise `0`. This is the default value.
- [&lt;line-width&gt;](Web-CSS-Reference-Values-line-width--a2541619d9.md)
  - : Sets the size of the gap using the keywords `thin`, `medium`, or `thick`, or a positive [length](Web-CSS-Reference-Values-length--3aea6e399e.md) value.
- [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage)
  - : Sets a non-negative [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) value. Percentages are relative to the inline-size of the content box.

## Description

The `column-gap` property sets the size of the gap between an element's columns. The property specifies a fixed-length gutter between items in a container, separating boxes in the container's inline axis. Negative values are invalid. Column gaps in multi-col containers are `1em` wide by default, while no gap is added between grid columns or flex items or rows. See [Defining CSS gaps](Web-CSS-Guides-Gaps-Defining_gaps--22b608974f.md) for more information about gaps by layout type.

Percentages are calculated against the [content box](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) size of the container element's inline axis when this size is definite, against `0` otherwise, except in grid layout, for which cyclic percentage sizes resolve against zero for determining [intrinsic size](https://developer.mozilla.org/en-US/docs/Glossary/intrinsic%20size) contributions but resolve against the element's content box when laying out the contents. See [Specifying gap values as percentages](Web-CSS-Guides-Gaps-Defining_gaps--22b608974f.md) for more information.

The column gap may contain a visible separator as a [gap decoration](Web-CSS-Guides-Gaps--a6854bc75f.md). To draw a rule between the columns, use the [column-rule](Web-CSS-Reference-Properties-column-rule--fa88431bb7.md) or the [rule](Web-CSS-Reference-Properties-rule--b36613b631.md) shorthand. The rule appears in the middle of the gap but has no effect on the size of the gap between the columns.

The `column-gap` property, along with the [row-gap](Web-CSS-Reference-Properties-row-gap--00c22a8680.md) property, can also be set by using the [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) shorthand, which sets both `row-gap` and `column-gap` in one declaration, in that order.

The `column-gap` property replaced the `grid-column-gap` property, which was initially defined in [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) for creating gaps between grid columns. `grid-column-gap` is now an alias for `column-gap`.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-gap)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-gap)

## Examples

### Flex layout

This example demonstrates using the `column-gap` property to create horizontal space between adjacent flex items.

#### HTML

We include six items in a container element:

```html
<div class="flexbox">
  <div></div>
  <div></div>
  <div></div>
  <div></div>
  <div></div>
  <div></div>
</div>
```

#### CSS

We set the [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property to `flex` and the [flex-flow](Web-CSS-Reference-Properties-flex-flow--1e67d4559e.md) property to `row wrap` to create a flex container with rows of items. This allows the items to flow onto new lines if needed. The flex items are each given a flex basis of either `200px` or `300px`.

We define a column rule with the [column-rule](Web-CSS-Reference-Properties-column-rule--fa88431bb7.md) property. The `column-gap` value is set to `20px` on the flex container, creating a `20px` gap between the adjacent flex items in each row. The column rule is drawn in the middle of the gap.

```css
.flexbox {
  display: flex;
  flex-flow: row wrap;
  column-rule: 1px solid magenta;

  column-gap: 20px;
}

.flexbox > div {
  border: 1px solid green;
  background-color: lime;
  height: 35px;
  flex: 200px;
}
div:nth-of-type(3n) {
  flex: 300px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-gap)

To set vertical space between flex rows, specify a non-zero value for the [row-gap](Web-CSS-Reference-Properties-row-gap--00c22a8680.md) property, optionally setting both `row-gap` and `column-gap` by using the `gap` shorthand.

### Grid layout

This example demonstrates using the `column-gap` property with a `<percentage>` value in a grid layout. It also demonstrates how the `column-gap` size is not affected by the size of the column rule.

#### HTML

We include seven items in a container element:

```html
<div id="grid">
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

We set the [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) to `grid`, the [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) to `400px` and the [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) to `repeat(3, 1fr)` to create a 400px-wide grid container with three columns and as many rows as needed. Each row is `100px` tall, as defined by the [grid-auto-rows](Web-CSS-Reference-Properties-grid-auto-rows--e78637bb00.md) property. Every odd grid item has a `lime` background color and the even grid items are semi-opaque.

We've also set a very wide, semi-opaque `column-rule` to demonstrate how the rule is painted behind the content, with the width of the rule having no impact on the size of the gap. The `column-gap` is set to `5%`, which creates a gap that is `20px` wide.

```css
#grid {
  display: grid;
  width: 400px;
  grid-template-columns: repeat(3, 1fr);
  grid-auto-rows: 100px;
  column-rule: 30px solid #ff00ff33;

  column-gap: 5%;
}

#grid > div {
  outline: 1px solid green;
  background-color: lime;
}
#grid > div:nth-of-type(even) {
  background-color: #00ff0033;
}
```

```css hidden
@layer no-support {
  @supports not (column-gap: 5%) {
    body::before {
      content: "Your browser doesn't support percent values";
      background-color: wheat;
      display: block;
      text-align: center;
      padding: 1rem 0;
    }
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-gap)

The column rule is wider than the column gap, and is visible only where the items drawn on top are semi-transparent.

### Multi-column layout

This example demonstrates using the `column-gap` property with a `<line-width>` keyword value in a multi-col layout.

#### HTML

```html
<p class="content-box">
  This is some multi-column text with a thin column gap created with the CSS
  `column-gap` property. The `normal` default value for the `column-gap`
  property in multi-col layout is 1em.
</p>
```

#### CSS

```css
.content-box {
  column-count: 3;
  column-gap: thin;
}
```

```css hidden
@layer no-support {
  @supports not (column-gap: thick) {
    body::before {
      content: "Your browser doesn't support the <line-width> keyword values";
      background-color: wheat;
      display: block;
      text-align: center;
      padding: 1rem 0;
    }
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-gap)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-gap)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-gap)

## See also

- [row-gap](Web-CSS-Reference-Properties-row-gap--00c22a8680.md)
- [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md)
- [column-rule](Web-CSS-Reference-Properties-column-rule--fa88431bb7.md)
- [rule](Web-CSS-Reference-Properties-rule--b36613b631.md)
- [Defining CSS gaps](Web-CSS-Guides-Gaps-Defining_gaps--22b608974f.md)
- [Basic concepts of grid layout: gutters](Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md)
- [Styling Columns](Web-CSS-Guides-Multicol_layout-Styling_columns--dfd8f19a10.md)
- [CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) module
