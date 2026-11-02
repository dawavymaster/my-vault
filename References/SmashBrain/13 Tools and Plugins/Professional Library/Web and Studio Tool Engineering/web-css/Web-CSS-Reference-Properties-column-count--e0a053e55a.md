---
title: MDN — `column-count` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-count
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9714082fd4cc8b73f2d6aa5c75636d0e384c22056994788f6fcfb7f7a62bb0f4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 181
---

# MDN — `column-count` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Multiple-column layout](../learn_web_development/Learn_web_development-Core-CSS_layout-Multiple-column_Layout--d5efbbced2.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Basic concepts of multi-column layouts](Web-CSS-Guides-Multicol_layout-Basic_concepts--7f61303f2e.md) · [`column-height` CSS property](Web-CSS-Reference-Properties-column-height--938273c6bf.md) · [`column-rule` CSS property](Web-CSS-Reference-Properties-column-rule--fa88431bb7.md) · [`column-rule-color` CSS property](Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-count) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/column-count/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/column-count/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.column-count`

## Reference text

The **`column-count`** [CSS](Web-CSS--2f6ea8623d.md) property breaks an element's content into the specified number of columns.

[MDN InteractiveExample — CSS Demo: column-count](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-count)

```css interactive-example-choice
column-count: 2;
```

```css interactive-example-choice
column-count: 3;
```

```css interactive-example-choice
column-count: 4;
```

```css interactive-example-choice
column-count: auto;
column-width: 8rem;
```

```html interactive-example
<section id="default-example">
  <p id="example-element">
    London. Michaelmas term lately over, and the Lord Chancellor sitting in
    Lincoln's Inn Hall. Implacable November weather. As much mud in the streets
    as if the waters had but newly retired from the face of the earth, and it
    would not be wonderful to meet a Megalosaurus, forty feet long or so,
    waddling like an elephantine lizard up Holborn Hill.
  </p>
</section>
```

```css interactive-example
#example-element {
  width: 100%;
  text-align: left;
}
```

## Syntax

```css
/* Keyword value */
column-count: auto;

/* <integer> value */
column-count: 3;

/* Global values */
column-count: inherit;
column-count: initial;
column-count: revert;
column-count: revert-layer;
column-count: unset;
```

### Values

This property is specified as a single value from the following list:

- `auto`
  - : The number of columns is determined by other CSS properties, such as [column-width](Web-CSS-Reference-Properties-column-width--53006a8a24.md).
- [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md)
  - : Is a strictly positive [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md) describing the ideal number of columns into which the content of the element will be flowed. If the [column-width](Web-CSS-Reference-Properties-column-width--53006a8a24.md) is also set to a non-`auto` value, it merely indicates the maximum allowed number of columns.

## Description

Setting the `column-count` to a value greater than `1` creates a multi-column layout. The element's content will be evenly distributed between the specified number of columns.

The `column-count` property, along with the [column-height](Web-CSS-Reference-Properties-column-height--938273c6bf.md) and [column-width](Web-CSS-Reference-Properties-column-width--53006a8a24.md) properties, can also be set by using the [columns](Web-CSS-Reference-Properties-columns--f08c756e97.md) shorthand.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-count)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-count)

## Examples

### Splitting a paragraph across three columns

#### HTML

```html
<p class="content-box">
  This is a bunch of text split into three columns using the CSS
  <code>column-count</code>
  property. The text is equally distributed over the columns.
</p>
```

#### CSS

```css
.content-box {
  column-count: 3;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-count)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-count)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-count)

## See also

- [column-height](Web-CSS-Reference-Properties-column-height--938273c6bf.md)
- [column-width](Web-CSS-Reference-Properties-column-width--53006a8a24.md)
- [columns](Web-CSS-Reference-Properties-columns--f08c756e97.md) shorthand
- [column-rule-color](Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md), [column-rule-style](Web-CSS-Reference-Properties-column-rule-style--b7a3ce85df.md), [column-rule-width](Web-CSS-Reference-Properties-column-rule-width--7227ff008e.md), [column-rule](Web-CSS-Reference-Properties-column-rule--fa88431bb7.md) shorthand
- [Learn: Multiple-column Layout](../learn_web_development/Learn_web_development-Core-CSS_layout-Multiple-column_Layout--d5efbbced2.md) (Learn Layout)
- [Basic Concepts of Multicol](Web-CSS-Guides-Multicol_layout-Basic_concepts--7f61303f2e.md)
