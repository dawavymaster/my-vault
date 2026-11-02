---
title: MDN — `text-box` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-box
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 978bd726e0f8cd420d7ccf177cc4e0de470ac806f4e457661ae315c729cb86e2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 462
---

# MDN — `text-box` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Leading](../glossary/Glossary-Leading--fbc83fecc3.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [`text-box-edge` CSS property](Web-CSS-Reference-Properties-text-box-edge--4bb3d722bf.md) · [`text-box-trim` CSS property](Web-CSS-Reference-Properties-text-box-trim--56d29a65b7.md) · [`<text-edge>` CSS type](Web-CSS-Reference-Values-text-edge--c1951f7790.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-box) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-box/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-box/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.text-box`

## Reference text

The **`text-box`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property corresponds to the [text-box-trim](Web-CSS-Reference-Properties-text-box-trim--56d29a65b7.md) and [text-box-edge](Web-CSS-Reference-Properties-text-box-edge--4bb3d722bf.md) properties, which together specify the amount of space to trim from the block-start edge and block-end edge of a text element's block container.

## Constituent properties

This property is a shorthand for the following CSS properties:

- [text-box-trim](Web-CSS-Reference-Properties-text-box-trim--56d29a65b7.md)
- [text-box-edge](Web-CSS-Reference-Properties-text-box-edge--4bb3d722bf.md)

## Syntax

```css
/* Single keyword */
text-box: normal;

/* One text-box-edge keyword */
text-box: trim-start text;
text-box: trim-both text;

/* Two text-box-edge keywords */
text-box: trim-start cap alphabetic;
text-box: trim-both ex text;

/* Global values */
text-box: inherit;
text-box: initial;
text-box: revert;
text-box: revert-layer;
text-box: unset;
```

### Values

The `text-box` value can be composed of a [text-box-trim](Web-CSS-Reference-Properties-text-box-trim--56d29a65b7.md) value and a [text-box-edge](Web-CSS-Reference-Properties-text-box-edge--4bb3d722bf.md) value separated by a space. See those pages for value descriptions.

The `text-box` property can also take a keyword of `normal`, which is equivalent to `text-box: none auto;`

If `text-box-trim` is omitted, it is set to `trim-both`. If `text-box-edge` is omitted, it is set to `auto`.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-box)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-box)

## Description

The height of text-only content is relative to the height of the font. In digital font files, the height contains all characters, including capital letters, ascenders, descenders, etc. Different fonts have different base line-heights, meaning that lines of text with the same `font-size` will produce line boxes of differing heights, affecting the appearance of spacing between lines.

The `text-box` properties enable trimming off extra spacing from the block-start edge and block-end edge of a text element's block container, which can include the [leading](../glossary/Glossary-Leading--fbc83fecc3.md) at the text's block-start edge and block-end edges, and the spacing defined inside the font (as described above). This makes it much easier to control text spacing in the block direction.

## Examples

### Basic `text-box` usage

In the following example, we have two `<p>` elements with classes of `one` and `two`.

We apply a `text-box` value of `trim-end cap alphabetic` to the first paragraph. The [text-box-edge](Web-CSS-Reference-Properties-text-box-edge--4bb3d722bf.md) value of `cap alphabetic` specifies trimming the over edge to the top of the capital letters and the under edge flush with the text baseline. Because the [text-box-trim](Web-CSS-Reference-Properties-text-box-trim--56d29a65b7.md) value is set to `trim-end`, only the under edge of the paragraph is trimmed.

We apply a `text-box` value of `trim-both ex alphabetic` to the second paragraph. The [text-box-edge](Web-CSS-Reference-Properties-text-box-edge--4bb3d722bf.md) value of `ex alphabetic` specifies trimming the over edge to the font's x-height (the top edge of the short lower-case letters) and the under edge flush with the text baseline. Because the [text-box-trim](Web-CSS-Reference-Properties-text-box-trim--56d29a65b7.md) value is set to `trim-both`, both the over _and_ under edge of the paragraph are trimmed.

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
.one {
  text-box: trim-end cap alphabetic;
}

.two {
  text-box: trim-both ex alphabetic;
}

p {
  border-top: 5px solid magenta;
  border-bottom: 5px solid magenta;
}
```

#### Result

The output is as follows. Note how we've included a top and bottom border on each paragraph, so that you can see how the space has been trimmed in each case.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-box)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-box)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-box)

## See also

- [text-box-edge](Web-CSS-Reference-Properties-text-box-edge--4bb3d722bf.md), [text-box-trim](Web-CSS-Reference-Properties-text-box-trim--56d29a65b7.md)
- [&lt;text-edge&gt;](Web-CSS-Reference-Values-text-edge--c1951f7790.md) data type
- [CSS inline layout](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Inline_layout) module
- [CSS text-box-edge](https://developer.chrome.com/blog/css-text-box-trim) on developer.chrome.com (2025)
