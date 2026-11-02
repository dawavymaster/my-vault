---
title: MDN — `direction` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/direction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2fbb029c78fefe00761cf8819de29c4731c3cc6ee06dff950124cbcbb87ff09b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 360
---

# MDN — `direction` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Handling different text directions](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_different_text--9acfe4775f.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Creating vertical form controls](Web-CSS-Guides-Writing_modes-Vertical_controls--33440b42da.md) · [`all` CSS property](Web-CSS-Reference-Properties-all--368d1e3bb1.md) · [`unicode-bidi` CSS property](Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md) · [`writing-mode` CSS property](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/direction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/direction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/direction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.direction`

## Reference text

> [!WARNING]
> Where possible, authors are encouraged to avoid using the `direction` CSS property and use the HTML [`dir`](../web-html/Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md) global attribute instead.

The **`direction`** [CSS](Web-CSS--2f6ea8623d.md) property sets the direction of text, table and grid columns, and horizontal overflow. Use `rtl` for languages written from right to left (like Hebrew or Arabic), and `ltr` for those written from left to right (like English and most other languages).

Note that text direction is usually defined within a document (e.g., with [HTML's `dir` attribute](../web-html/Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md)) rather than through direct use of the `direction` property.

[MDN InteractiveExample — CSS Demo: direction](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/direction)

```css interactive-example-choice
direction: ltr;
```

```css interactive-example-choice
direction: rtl;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="transition-all" id="example-element">
    <div>1</div>
    <div>2</div>
    <div>3</div>
    <div>4</div>
  </div>
</section>
```

```css interactive-example
#example-element {
  border: 1px solid #c5c5c5;
  padding: 0.75em;
  width: 80%;
  max-height: 300px;
  display: flex;
}

#example-element > div {
  background-color: rgb(0 0 255 / 0.2);
  border: 3px solid blue;
  margin: 10px;
  flex: 1;
}
```

## Syntax

```css
/* Keyword values */
direction: ltr;
direction: rtl;

/* Global values */
direction: inherit;
direction: initial;
direction: revert;
direction: revert-layer;
direction: unset;
```

### Values

This property is specified as one of the following keyword values:

- `ltr`
  - : Text and other elements go from left to right. This is the default value.
- `rtl`
  - : Text and other elements go from right to left.

For the `direction` property to have any effect on inline-level elements, the [unicode-bidi](Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md) property's value must be `embed` or `override`.

## Description

The property sets the base text direction of block-level elements and the direction of embeddings created by the [unicode-bidi](Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md) property. It also sets the default alignment of text, block-level elements, and the direction that cells flow within a table or grid row.

Unlike the `dir` attribute in HTML, the `direction` property is not inherited from table columns into table cells, since CSS inheritance follows the document tree, and table cells are inside of rows but not inside of columns.

The `direction` and [unicode-bidi](Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md) properties are the only two properties which are not affected by the [all](Web-CSS-Reference-Properties-all--368d1e3bb1.md) shorthand property.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/direction)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/direction)

## Examples

### Setting right-to-left direction

In the example below are two strings of text, both which are displaying using `direction: rtl`. While the Arabic text is displayed correctly with this setting, the English text now has a full stop in an unusual location.

```css
blockquote {
  direction: rtl;
  width: 300px;
}
```

```html
<blockquote>
  <p>This paragraph is in English but incorrectly goes right to left.</p>
</blockquote>

<blockquote>
  <p>هذه الفقرة باللغة العربية ، لذا يجب الانتقال من اليمين إلى اليسار.</p>
</blockquote>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/direction)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/direction)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/direction)

## See also

- [unicode-bidi](Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md)
- [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)
- SVG [direction](../web-svg/Web-SVG-Reference-Attribute-direction--fac67e515a.md) attribute
- The HTML [`dir`](../web-html/Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md) global attribute
- [Creating vertical form controls](Web-CSS-Guides-Writing_modes-Vertical_controls--33440b42da.md)
- [Handling different text directions](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_different_text--9acfe4775f.md)
