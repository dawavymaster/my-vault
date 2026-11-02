---
title: MDN — `text-box-edge` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-box-edge
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3e26720eec65acc8e252ab692b3c96d49299928124c8fe8cb2f33b0dc14e3b47
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 651
---

# MDN — `text-box-edge` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Leading](../glossary/Glossary-Leading--fbc83fecc3.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`text-box` CSS property](Web-CSS-Reference-Properties-text-box--d5b41919c1.md) · [`text-box-trim` CSS property](Web-CSS-Reference-Properties-text-box-trim--56d29a65b7.md) · [`writing-mode` CSS property](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) · [`<text-edge>` CSS type](Web-CSS-Reference-Values-text-edge--c1951f7790.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-box-edge) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-box-edge/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-box-edge/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.text-box-edge`

## Reference text

The **`text-box-edge`** [CSS](Web-CSS--2f6ea8623d.md) property specifies an amount of space to trim from a text element's block container.

## Syntax

```css
/* Single keyword */
text-box-edge: auto;
text-box-edge: text;

/* Two <text-edge> values */
text-box-edge: text text;
text-box-edge: text alphabetic;
text-box-edge: cap alphabetic;
text-box-edge: ex text;

/* Global values */
text-box-edge: inherit;
text-box-edge: initial;
text-box-edge: revert;
text-box-edge: revert-layer;
text-box-edge: unset;
```

### Value

The `text-box-edge` property value is specified as `auto` or a [&lt;text-edge&gt;](Web-CSS-Reference-Values-text-edge--c1951f7790.md) value:

- `auto`
  - : The default value. Equivalent to the `text-edge` value `text`.
- [&lt;text-edge&gt;](Web-CSS-Reference-Values-text-edge--c1951f7790.md)
  - : One or two separate keywords representing over and under edge positions to trim the text element's block container to.
    - If two values are specified, the first value specifies the trimming behavior to apply to the block-start (over) edge of the text, and the second value specifies the trimming behavior to apply to the block-end (under) edge of the text.
      - Valid over edge trimming values: `text`, `cap`, and `ex`.
      - Valid under edge trimming values: `text` and `alphabetic`.
    - If one value is specified, it specifies the over _and_ under edge trimming behavior. At the time of writing, the only valid single value is `text`.

## Description

The `text-box-edge` property specifies an amount of space to trim from a text element's block container.

Vertical spacing differs between fonts, making consistent typesetting historically challenging on the web. The `text-box-edge` property — along with its counterpart property [text-box-trim](Web-CSS-Reference-Properties-text-box-trim--56d29a65b7.md), which specifies which edge(s) to trim space from — makes consistent typesetting easier to achieve. The `text-box-edge` property has no effect if `text-box-trim` is not set or is set to `none`.

The height of text-only content is relative to the height of the font. In digital font files, the height contains all characters, including capital letters, ascenders, descenders, etc. Different fonts have different base line-heights, meaning that lines of text with the same `font-size` will produce line boxes of differing heights, affecting the appearance of spacing between lines.

The `text-box-edge` property allows you to trim space from the start and/or end edge of the text's block container. This can include the [leading](../glossary/Glossary-Leading--fbc83fecc3.md) at the text's block-start edge and block-end edges and the spacing defined inside the font (as described above). It does this by specifying a [&lt;text-edge&gt;](Web-CSS-Reference-Values-text-edge--c1951f7790.md) value that indicates the over edge and under edge to trim the space to.

Which edge(s) to trim space from is specified using the [text-box-trim](Web-CSS-Reference-Properties-text-box-trim--56d29a65b7.md) property. For example, you can choose to trim space from the over edge or the under edge of the text's block container, or both.

These properties make it much easier to control text spacing in the block direction.

The `text-box-edge` property, along with the [text-box-trim](Web-CSS-Reference-Properties-text-box-trim--56d29a65b7.md) property, can also be set by using the [text-box](Web-CSS-Reference-Properties-text-box--d5b41919c1.md) shorthand.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-box-edge)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-box-edge)

## Examples

### Basic `text-box-edge` usage

The most common `text-box-edge` values you'll use for horizontal [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) languages such as English or Arabic are `cap alphabetic` and `ex alphabetic`. The `cap` value trims the over edge of the text element's block container to the top of the capital letters, whereas `ex` trims the over edge to the font's x-height (the top edge of the short lower-case letters). In each case, `alphabetic` trims the under-edge flush with the text baseline.

In this example, we demonstrate the effect of both of these common values, on two [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) elements. Additionally, a [text-box-trim](Web-CSS-Reference-Properties-text-box-trim--56d29a65b7.md) value of `trim-both` has been set on both of them, so that their start _and_ end edges are trimmed.

```html hidden
<p class="one">This is .one</p>

<p class="two">This is .two</p>
```

```css hidden
html {
  font-family: sans-serif;
  height: 100%;
}

body {
  height: inherit;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 100px;
}

p {
  margin: 0;
  font-size: 6rem;
  font-weight: bold;
}
```

```css
p {
  text-box-trim: trim-both;
  border-top: 5px solid magenta;
  border-bottom: 5px solid magenta;
}

.one {
  text-box-edge: cap alphabetic;
}

.two {
  text-box-edge: ex alphabetic;
}
```

#### Result

The output is as follows. Note how we've included a top and bottom border on each paragraph, so that you can see how the space has been trimmed in each case.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-box-edge)

### Interactive `text-box-edge` value comparison

For a complete interactive `text-box-edge` example, see the [`text-box-trim` page](Web-CSS-Reference-Properties-text-box-trim--56d29a65b7.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-box-edge)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-box-edge)

## See also

- [text-box](Web-CSS-Reference-Properties-text-box--d5b41919c1.md), [text-box-trim](Web-CSS-Reference-Properties-text-box-trim--56d29a65b7.md)
- [&lt;text-edge&gt;](Web-CSS-Reference-Values-text-edge--c1951f7790.md) data type
- [CSS inline layout](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Inline_layout) module
- [CSS text-box-edge](https://developer.chrome.com/blog/css-text-box-trim) on developer.chrome.com (2025)
