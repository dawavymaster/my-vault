---
title: MDN — `margin` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6cf82994db380459ba13bf853b7f171f9c5be73167ea026d7513079aa2f30258
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 470
---

# MDN — `margin` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Replaced elements](../glossary/Glossary-Replaced_elements--12ddf41444.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) · [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) · [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) · [Mastering margin collapsing](Web-CSS-Guides-Box_model-Margin_collapsing--5ff625ee4c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/margin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/margin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.margin`

## Reference text

The **`margin`** [CSS](Web-CSS--2f6ea8623d.md) shorthand property sets the [margin area](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) on all four sides of an element.

[MDN InteractiveExample — CSS Demo: margin](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin)

```css interactive-example-choice
margin: 1em;
```

```css interactive-example-choice
margin: 5% 0;
```

```css interactive-example-choice
margin: 10px 50px 20px;
```

```css interactive-example-choice
margin: 10px 50px 20px 0;
```

```css interactive-example-choice
margin: 0;
```

```html interactive-example
<section id="default-example">
  <div id="container">
    <div class="row"></div>
    <div class="row transition-all" id="example-element"></div>
    <div class="row"></div>
  </div>
</section>
```

```css interactive-example
#container {
  width: 300px;
  height: 200px;
  display: flex;
  align-content: flex-start;
  flex-direction: column;
  justify-content: flex-start;
}

.row {
  height: 33.33%;
  display: inline-block;
  border: solid #ce7777 10px;
  background-color: #2b3a55;
  flex-shrink: 0;
}

#example-element {
  border: solid 10px #ffbf00;
  background-color: #2b3a55;
}
```

## Constituent properties

This property is a shorthand for the following CSS properties:

- [margin-top](Web-CSS-Reference-Properties-margin-top--3d98887bd5.md)
- [margin-right](Web-CSS-Reference-Properties-margin-right--2a01f93b03.md)
- [margin-bottom](Web-CSS-Reference-Properties-margin-bottom--ea3476c239.md)
- [margin-left](Web-CSS-Reference-Properties-margin-left--7f340a3fd2.md)

## Syntax

```css
/* apply to all four sides */
margin: 1em;
margin: -3px;

/* top and bottom | left and right */
margin: 5% auto;

/* top | left and right | bottom */
margin: 1em auto 2em;

/* top | right | bottom | left */
margin: 2px 1em 0 auto;

/* anchor-size() values */
margin: 5% anchor-size(width);
margin: calc(anchor-size(width) / 4) 1em 0
  anchor-size(--my-anchor self-inline, 50px);

/* Keyword value */
margin: auto;

/* Global values */
margin: inherit;
margin: initial;
margin: revert;
margin: revert-layer;
margin: unset;
```

The `margin` property may be specified using one, two, three, or four values. Each value is a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md), a [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md), or the keyword `auto`. Negative values draw the element closer to its neighbors than it would be by default.

- When **one** value is specified, it applies the same margin to **all four sides**.
- When **two** values are specified, the first margin applies to the **top and bottom**, the second to the **left and right**.
- When **three** values are specified, the first margin applies to the **top**, the second to the **right and left**, the third to the **bottom**.
- When **four** values are specified, the margins apply to the **top**, **right**, **bottom**, and **left** in that order (clockwise).

### Values

- [length](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : The size of the margin as a fixed value.
    - For _anchor-positioned elements_, the [anchor-size()](Web-CSS-Reference-Values-anchor-size--f8d37e872b.md) function resolves to a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) value relative to the associated _anchor element_'s width or height (see [Setting element margin based on anchor size](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md)).

- [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : The size of the margin as a percentage, relative to the inline size (_width_ in a horizontal language, defined by [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)) of the [containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md).
- `auto`
  - : The browser selects a suitable margin to use. For example, in certain cases this value can be used to center an element.

## Description

This property can be used to set a margin on all four sides of an element. Margins create extra space _around_ an element, unlike [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md), which creates extra space _within_ an element.

The top and bottom margins have no effect on _non-[replaced](../glossary/Glossary-Replaced_elements--12ddf41444.md)_ inline elements, such as [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) or [code](../web-html/Web-HTML-Reference-Elements-code--e62b37f4b3.md).

### Horizontal centering

You can horizontally center an element within its parent by setting `margin: 0 auto;`.

A more common method to center an element horizontally is by setting `display: flex;` and [`justify-content: center;`](Web-CSS-Reference-Properties-justify-content--63a1418125.md) on a container, which [centers its flex item](Web-CSS-Guides-Flexible_box_layout-Aligning_items--cd42585023.md) children.

### Margin collapsing

Elements' top and bottom margins are sometimes collapsed into a single margin that is equal to the larger of the two margins. See [Mastering margin collapsing](Web-CSS-Guides-Box_model-Margin_collapsing--5ff625ee4c.md) for more information.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin)

## Examples

### Basic example

#### HTML

```html
<div class="center">This element is centered.</div>

<div class="outside">This element is positioned outside of its container.</div>
```

#### CSS

```css
.center {
  margin: auto;
  background: lime;
  width: 66%;
}

.outside {
  margin: 3rem 0 0 -3rem;
  background: cyan;
  width: 66%;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin)

### More examples

```css
margin: 5%; /* All sides: 5% margin */

margin: 10px; /* All sides: 10px margin */

margin: 1.6em 20px; /* top and bottom: 1.6em margin */
/* left and right: 20px margin */

margin: 10px 3% -1em; /* top:            10px margin */
/* left and right: 3% margin   */
/* bottom:         -1em margin */

margin: 10px 3px 30px 5px; /* top:    10px margin */
/* right:  3px margin  */
/* bottom: 30px margin */
/* left:   5px margin  */

margin: 2em auto; /* top and bottom: 2em margin   */
/* Box is horizontally centered */

margin: auto; /* top and bottom: 0 margin     */
/* Box is horizontally centered */
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/margin)

## See also

- [margin-top](Web-CSS-Reference-Properties-margin-top--3d98887bd5.md), [margin-right](Web-CSS-Reference-Properties-margin-right--2a01f93b03.md), [margin-bottom](Web-CSS-Reference-Properties-margin-bottom--ea3476c239.md), and [margin-left](Web-CSS-Reference-Properties-margin-left--7f340a3fd2.md)
- [margin-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-block-start), [margin-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-block-end), [margin-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-start), and [margin-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-end)
- [margin-block](Web-CSS-Reference-Properties-margin-block--bd6c984f4c.md) and [margin-inline](Web-CSS-Reference-Properties-margin-inline--6d3cac4b34.md) shorthands
- [Mastering margin collapsing](Web-CSS-Guides-Box_model-Margin_collapsing--5ff625ee4c.md)
- [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) guide
- [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) module
