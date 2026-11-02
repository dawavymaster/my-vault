---
title: MDN — `columns` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/columns
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 06089554a231fe886c27df4405ddd74268e82c00614f706191e6e3eb54bb8438
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 464
---

# MDN — `columns` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Multiple-column layout](../learn_web_development/Learn_web_development-Core-CSS_layout-Multiple-column_Layout--d5efbbced2.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [CSS paged media](Web-CSS-Guides-Paged_media--7933629505.md) · [`column-count` CSS property](Web-CSS-Reference-Properties-column-count--e0a053e55a.md) · [`column-height` CSS property](Web-CSS-Reference-Properties-column-height--938273c6bf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/columns) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/columns/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/columns/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.columns`

## Reference text

The **`columns`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property sets the maximum number of columns to use when drawing an element's contents, along with the minimum width and maximum height of the element's columns.

[MDN InteractiveExample — CSS Demo: columns](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/columns)

```css interactive-example-choice
columns: 2;
```

```css interactive-example-choice
columns: 6rem auto;
```

```css interactive-example-choice
columns: 12em;
```

```css interactive-example-choice
columns: 2 / 5em;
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
  min-width: 21rem;
  text-align: left;
}
```

## Constituent properties

This property is a shorthand for the following CSS properties:

- [column-count](Web-CSS-Reference-Properties-column-count--e0a053e55a.md)
- [column-width](Web-CSS-Reference-Properties-column-width--53006a8a24.md)
- [column-height](Web-CSS-Reference-Properties-column-height--938273c6bf.md)

## Syntax

```css
/* Column width */
columns: 18em;

/* Column count */
columns: auto;
columns: 2;

/* Column width and count */
columns: 2 auto;
columns: auto 12em;
columns: auto auto;

/* Column width and/or count, and column height */
columns: 18em / 10em;
columns: 2 / 90vh;
columns: 2 auto / 300px;

/* Global values */
columns: inherit;
columns: initial;
columns: revert;
columns: revert-layer;
columns: unset;
```

The `columns` property value may be specified as a [`<column-count>`](Web-CSS-Reference-Properties-column-count--e0a053e55a.md) and/or a [`<column-width>`](Web-CSS-Reference-Properties-column-width--53006a8a24.md) value, in any order, optionally followed by a [`<column-height>`](Web-CSS-Reference-Properties-column-height--938273c6bf.md) value preceded by a forward slash (`/`).

### Values

- `<'column-width'>`
  - : The ideal column width, defined as a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) or the keyword `auto`. The actual width may be wider or narrower to fit the available space. See [column-width](Web-CSS-Reference-Properties-column-width--53006a8a24.md).
- `<'column-count'>`
  - : The ideal number of columns into which the element's content should be flowed, defined as an [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md) or the keyword `auto`. If specified as an `<integer>`, it defines the maximum allowable number of columns. See [column-count](Web-CSS-Reference-Properties-column-count--e0a053e55a.md).
- `<'column-height'>`
  - : The height of the columns defined as a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) or the keyword `auto`. See [column-height](Web-CSS-Reference-Properties-column-height--938273c6bf.md).

> [!NOTE]
> Setting a `<column-height>` value resets the [column-wrap](Web-CSS-Reference-Properties-column-wrap--ac279ef7ad.md) property to its initial value, `auto`. When `<column-height>` is set to a `<length>`, the [column-wrap](Web-CSS-Reference-Properties-column-wrap--ac279ef7ad.md) `auto` value resolves to `wrap`. When `<column-height>` is set to `auto`, it resolves to `nowrap`.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/columns)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/columns)

## Examples

### Setting three equal columns

This example shows how to split a text container into three equal columns.

#### HTML

We include a basic [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element containing text content.

```html live-sample___three_equal_columns
<p class="content-box">
  This is a bunch of text split into three columns using the CSS
  <code>columns</code>
  property. The text is equally distributed over the columns.
</p>
```

#### CSS

We set a `columns` property value on the paragraph that includes a `<column-count>` value of `3` and a `<column-width>` value of `auto`.

```css hidden live-sample___three_equal_columns
body {
  width: 60%;
  margin: 0 auto;
}
```

```css live-sample___three_equal_columns
.content-box {
  columns: 3 auto;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/columns)

Note how the text is split up into three columns.

### Creating wrapping, fixed height columns

This example demonstrates including a `<column-height>` value with the `columns` shorthand property to split a text container into fixed-height columns that wrap onto new lines when the container inline edge is reached.

#### HTML

We include a basic [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element with some text.

```html live-sample___fixed-height
<p class="content-box">
  This is a bunch of text split into three columns using the CSS
  <code>columns</code> property. This includes a <code>column-count</code> value
  of <code>3</code>, a <code>column-width</code> value of <code>auto</code>, and
  a <code>column-height</code> value of <code>5em</code>. The
  <code>column-wrap</code> value is set to its initial value, <code>auto</code>;
  when a <code>column-height</code> value is included,
  <code>column-wrap: auto</code> resolves to <code>wrap</code>, which allows the
  columns to wrap onto multiple rows. The text is equally distributed over the
  columns, and placed into multiple rows.
</p>
```

#### CSS

We set a `columns` property value on the paragraph that includes a `<column-count>` value of `3`, a `<column-width>` value of `auto`, and a `<column-height>` value of `5em`. Because the `<column-height>` is set to a `<length>`, the paragraph's [column-wrap](Web-CSS-Reference-Properties-column-wrap--ac279ef7ad.md) value computes to `wrap`, which allows the columns to wrap onto multiple rows.

```css live-sample___fixed-height
.content-box {
  columns: 3 auto / 5em;
}
```

```css hidden live-sample___fixed-height
body {
  width: 60%;
  margin: 0 auto;
}
```

```css hidden live-sample___fixed-height
@supports not (columns: 3 auto / 5em) {
  body::before {
    content: "Your browser does not support the 'column-height' property.";
    background-color: wheat;
    position: fixed;
    inset: 40% 0;
    height: fit-content;
    text-align: center;
    padding: 1rem 0;
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/columns)

Note how the text is split up into three columns. Each column is `5em` high. After every third column, the columns wrap onto a new line in the block direction.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/columns)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/columns)

## See also

- [widows](Web-CSS-Reference-Properties-widows--fb778c46f1.md)
- [orphans](Web-CSS-Reference-Properties-orphans--9f31580182.md)
- [Paged media](Web-CSS-Guides-Paged_media--7933629505.md)
- [Learn: Multiple-column Layout](../learn_web_development/Learn_web_development-Core-CSS_layout-Multiple-column_Layout--d5efbbced2.md)
