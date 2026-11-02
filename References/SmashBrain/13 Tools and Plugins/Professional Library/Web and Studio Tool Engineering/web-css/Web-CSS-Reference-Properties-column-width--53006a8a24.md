---
title: MDN — `column-width` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-width
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8a495ef1e9becb11f6d85e3c04ec019319b695e9b86038184d2dac8c9a1e5255
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 265
---

# MDN — `column-width` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Multiple-column layout](../learn_web_development/Learn_web_development-Core-CSS_layout-Multiple-column_Layout--d5efbbced2.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Basic concepts of multi-column layouts](Web-CSS-Guides-Multicol_layout-Basic_concepts--7f61303f2e.md) · [`column-count` CSS property](Web-CSS-Reference-Properties-column-count--e0a053e55a.md) · [`column-gap` CSS property](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md) · [`column-height` CSS property](Web-CSS-Reference-Properties-column-height--938273c6bf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-width) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/column-width/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/column-width/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.column-width`

## Reference text

The **`column-width`** [CSS](Web-CSS--2f6ea8623d.md) property sets the ideal column width in a multi-column layout.

[MDN InteractiveExample — CSS Demo: column-width](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-width)

```css interactive-example-choice
column-width: auto;
```

```css interactive-example-choice
column-width: 6rem;
```

```css interactive-example-choice
column-width: 120px;
```

```css interactive-example-choice
column-width: 18ch;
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
  columns: auto;
  text-align: left;
}
```

## Syntax

```css
/* Keyword value */
column-width: auto;

/* <length> values */
column-width: 60px;
column-width: 15.5em;
column-width: 3.3vw;

/* Global values */
column-width: inherit;
column-width: initial;
column-width: revert;
column-width: revert-layer;
column-width: unset;
```

### Values

This property is specified as one of the following values:

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : Indicates the optimal column width. The actual column width may differ from the specified value: it may be wider when necessary to fill available space, and narrower when the available space is too small. The value must be strictly positive or the declaration is invalid. Percentage values are also invalid.
- `auto`
  - : The width of the column is determined by other CSS properties, such as [column-count](Web-CSS-Reference-Properties-column-count--e0a053e55a.md).

## Description

The `column-width` property specifies the preferred column width in a multi-column layout. The container will have as many columns as can fit without any of them having a width less than the `column-width` value. If the width of the container is narrower than the specified value, the single column's width will be smaller than the declared column width.

This property can help you create responsive designs that fit different screen sizes. Especially in the presence of the [column-count](Web-CSS-Reference-Properties-column-count--e0a053e55a.md) property (which has precedence), you must specify all related length values to achieve an exact column width. In horizontal text, these are [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), `column-width`, [column-gap](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md), and [column-rule-width](Web-CSS-Reference-Properties-column-rule-width--7227ff008e.md).

The `column-width` property, along with the [column-height](Web-CSS-Reference-Properties-column-height--938273c6bf.md) and [column-count](Web-CSS-Reference-Properties-column-count--e0a053e55a.md) properties, can also be set by using the [columns](Web-CSS-Reference-Properties-columns--f08c756e97.md) shorthand.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-width)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-width)

## Examples

### Setting column width in pixels

#### HTML

```html
<p class="content-box">
  Lorem ipsum dolor sit amet, consectetuer adipiscing elit, sed diam nonummy
  nibh euismod tincidunt ut laoreet dolore magna aliquam erat volutpat. Ut wisi
  enim ad minim veniam, quis nostrud exercitation ullamcorper suscipit lobortis
  nisl ut aliquip ex ea commodo consequat.
</p>
```

#### CSS

```css
.content-box {
  column-width: 100px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-width)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-width)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/column-width)

## See also

- [column-count](Web-CSS-Reference-Properties-column-count--e0a053e55a.md)
- [column-height](Web-CSS-Reference-Properties-column-height--938273c6bf.md)
- [columns](Web-CSS-Reference-Properties-columns--f08c756e97.md) shorthand
- [Learn: Multiple-column Layout](../learn_web_development/Learn_web_development-Core-CSS_layout-Multiple-column_Layout--d5efbbced2.md) (Learn Layout)
- [Basic Concepts of Multicol](Web-CSS-Guides-Multicol_layout-Basic_concepts--7f61303f2e.md)
