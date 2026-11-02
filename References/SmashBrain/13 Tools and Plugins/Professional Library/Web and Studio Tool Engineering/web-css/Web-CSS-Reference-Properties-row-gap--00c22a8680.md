---
title: MDN — `row-gap` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-gap
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9dd1573aec4efaae97fa0bddcead3a5442f9ed9844d206a496a548b23a6af03f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 799
---

# MDN — `row-gap` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Gutters](../glossary/Glossary-Gutters--6f65fe7c2f.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) · [CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) · [Defining CSS gaps](Web-CSS-Guides-Gaps-Defining_gaps--22b608974f.md) · [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-gap) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/row-gap/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/row-gap/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.row-gap`

## Reference text

The **`row-gap`** [CSS](Web-CSS--2f6ea8623d.md) property sets the size of the gap ([gutter](../glossary/Glossary-Gutters--6f65fe7c2f.md)) between an element's rows in multi-column, flexible box, and grid layouts.

[MDN InteractiveExample — CSS Demo: row-gap](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-gap)

```css interactive-example-choice
row-gap: 0;
```

```css interactive-example-choice
row-gap: 1ch;
```

```css interactive-example-choice
row-gap: 1em;
```

```css interactive-example-choice
row-gap: 20px;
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
row-gap: normal;

/* <length-percentage> value */
row-gap: 20px;
row-gap: 1em;
row-gap: 3vmin;
row-gap: 0.5cm;
row-gap: 10%;
row-gap: calc(10% - 6px);

/* <line-width> values */
row-gap: thin;
row-gap: medium;
row-gap: thick;

/* Global values */
row-gap: inherit;
row-gap: initial;
row-gap: revert;
row-gap: revert-layer;
row-gap: unset;
```

### Values

This property is specified as a single value from the following list:

- `normal`
  - : For multi-column layout, resolves to `1em`; otherwise `0`. This is the default value.
- [&lt;line-width&gt;](Web-CSS-Reference-Values-line-width--a2541619d9.md)
  - : Sets the size of the gap using the keywords `thin`, `medium`, or `thick`, or a positive [length](Web-CSS-Reference-Values-length--3aea6e399e.md) value.
- [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage)
  - : Sets a non-negative [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) value. Percentages are relative to the block-size of the content box or `0`.

## Description

The `row-gap` property sets the size of the gap between an element's rows.
This gap may contain a visible separator as a gap decoration. If there is a rule between rows, it will appear in the middle of the gap, but has no impact on the gap size. These decorative lines can be added to the otherwise "empty space" by using the [row-rule](Web-CSS-Reference-Properties-row-rule--66d6bf476d.md) property or [rule](Web-CSS-Reference-Properties-rule--b36613b631.md) shorthand.

Defined in [CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md), the property can be used in multi-column, flexible box, and grid layouts. The `row-gap`, along with the [column-gap](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md) property, can also be set using the [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) shorthand property, in that order. The `row-gap` property replaced the `grid-row-gap` property, which was limited to [CSS grid layouts](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md). Now `grid-row-gap` is an alias for `row-gap`.

The property specifies a fixed-length gutter between items in a container, separating boxes in the container's block axis. Negative values are invalid. The default value `normal` resolves to `1em` on multi-column containers, and `0` everywhere else. See [Defining CSS gaps](Web-CSS-Guides-Gaps-Defining_gaps--22b608974f.md) for more information about gaps by layout type.

Percentages resolve against the [content box](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) size of the container element's block axis when this size is definite, against `0` otherwise, except in grid layout, for which cyclic percentage sizes resolve against zero for determining [intrinsic size](https://developer.mozilla.org/en-US/docs/Glossary/intrinsic%20size) contributions but resolve against the element's content box when laying out the contents. See [Specifying gap values as percentages](Web-CSS-Guides-Gaps-Defining_gaps--22b608974f.md) for more information.

In grid layouts, the effect of the gap is as though the grid lines between grid rows acquired the thickness of the property's value: the grid track between two rows is the space between the gutters that represent them. When it comes to track sizing, each gutter is treated as an extra, empty, fixed-size track of the specified size, which is spanned by any grid items that spans across more than one row. While treated as empty for sizing, the gap created may contain a [row-rule](Web-CSS-Reference-Properties-row-rule--66d6bf476d.md).

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-gap)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-gap)

## Examples

### Flex layout

This example demonstrates using the `row-gap` property to create horizontal space between adjacent rows of flex items. It also demonstrates how the `row-gap` size is not affected by the size of the row rule.

#### HTML

We include six items in a container element:

```html
<div id="flexbox">
  <div></div>
  <div></div>
  <div></div>
  <div></div>
  <div></div>
  <div></div>
</div>
```

#### CSS

We set the [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) to `flex`, set the [flex-flow](Web-CSS-Reference-Properties-flex-flow--1e67d4559e.md) to `row wrap` to create a flex container with rows of flex items that flow onto new lines as needed, and limit the [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) to `300px`. We also add a [row-rule](Web-CSS-Reference-Properties-row-rule--66d6bf476d.md), which will draw a 30px-wide, dashed, magenta line in the middle of the gap.

The `row-gap` value is set as `20px` on the flex container to create a `20px` gap between the adjacent flex rows.

We also set a background color on the flex items, with most being semi-opaque, to demonstrate how the rule is visible under the flex items when it is wider than the gap.

```css
#flexbox {
  display: flex;
  flex-flow: row wrap;
  width: 300px;
  row-rule: 30px dashed magenta;

  row-gap: 20px;
}

#flexbox > div {
  border: 1px solid green;
  background-color: #00ff0033;
  flex: 1 1 100px;
  height: 50px;
}
#flexbox > div:nth-of-type(3n-1) {
  background-color: lime;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-gap)

To set vertical space between flex items, specify a non-zero value for the [column-gap](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md) property, optionally setting both `row-gap` and `column-gap` by using the `gap` shorthand.

### Grid layout

This example demonstrates using the `row-gap` property with a `<percentage>` value in a grid layout.

#### HTML

We include five items in a container element:

```html
<div id="grid">
  <div></div>
  <div></div>
  <div></div>
  <div></div>
  <div></div>
</div>
```

#### CSS

We set the [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property to `grid`, the [height](Web-CSS-Reference-Properties-height--40f535d07f.md) to `240px`, the [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) to `350px` and [grid-template-rows](Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md) to `repeat(3, 1fr)` to create a 350px-wide grid container with three columns and as many rows as needed. Each row is `100px` tall, as defined by the [grid-template-rows](Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md) property.

The `row-gap` is set to `5%`. The container height is `240px`. The `5%` value creates a row gap that is `12px` tall, leaving `216px` for three rows of grid items, meaning each row is `72px` tall.

```css
#grid {
  display: grid;
  height: 240px;
  width: 350px;
  grid-template-rows: repeat(3, 1fr);
  grid-template-columns: 150px 1fr;

  row-gap: 5%;
}
```

```css hidden
body {
  padding: 1em;
}

#grid > div {
  outline: 1px solid green;
  background-color: lime;
}
@layer no-support {
  @supports not (row-gap: 5%) {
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-gap)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-gap)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-gap)

## See also

- [column-gap](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md)
- [row-rule](Web-CSS-Reference-Properties-row-rule--66d6bf476d.md)
- [rule](Web-CSS-Reference-Properties-rule--b36613b631.md)
- [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md)
- [Defining CSS gaps](Web-CSS-Guides-Gaps-Defining_gaps--22b608974f.md)
- [Basic concepts of grid layout: gutters](Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md)
- [CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) module
