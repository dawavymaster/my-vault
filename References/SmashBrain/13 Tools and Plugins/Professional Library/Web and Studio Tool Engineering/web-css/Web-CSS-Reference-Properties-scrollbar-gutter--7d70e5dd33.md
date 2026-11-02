---
title: MDN — `scrollbar-gutter` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scrollbar-gutter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 81a2bcea7e52929735041048bf211740e1c90d98e445704c4f07edc5285c282b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 540
---

# MDN — `scrollbar-gutter` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) · [CSS scrollbars styling](Web-CSS-Guides-Scrollbars_styling--60180768a3.md) · [`scrollbar-color` CSS property](Web-CSS-Reference-Properties-scrollbar-color--f2fa1cd00c.md) · [`scrollbar-width` CSS property](Web-CSS-Reference-Properties-scrollbar-width--8d92951414.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scrollbar-gutter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/scrollbar-gutter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/scrollbar-gutter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.scrollbar-gutter`

## Reference text

The **`scrollbar-gutter`** [CSS](Web-CSS--2f6ea8623d.md) property allows authors to reserve space for the scrollbar, preventing unwanted layout changes as the content grows while also avoiding unnecessary visuals when scrolling isn't needed.

An element's _scrollbar gutter_ is the space between the inner border edge and the outer padding edge, where the browser may display a scrollbar. If no scrollbar is present, the gutter will be painted as an extension of the padding.

The browser determines whether _classic_ scrollbars or _overlay_ scrollbars are used:

- Classic scrollbars are always placed in a gutter, consuming space when present.
- Overlay scrollbars are placed over the content, not in a gutter, and are usually partially transparent.

## Syntax

```css
/* Initial value */
scrollbar-gutter: auto;

/* "stable" keyword, with optional modifier */
scrollbar-gutter: stable;
scrollbar-gutter: stable both-edges;

/* Global values */
scrollbar-gutter: inherit;
scrollbar-gutter: initial;
scrollbar-gutter: revert;
scrollbar-gutter: revert-layer;
scrollbar-gutter: unset;
```

### Values

- `auto`
  - : The initial value. Classic scrollbars create a gutter when `overflow` is `scroll`, or when `overflow` is `auto` and the box is overflowing. Overlay scrollbars do not consume space.
- `stable`
  - : When using classic scrollbars, the gutter will be present if `overflow` is `auto`, `scroll`, or `hidden` even if the box is not overflowing. When using overlay scrollbars, the gutter will not be present.
- `both-edges`
  - : If a gutter would be present on one of the inline start/end edges of the box, another will be present on the opposite edge as well.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scrollbar-gutter)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scrollbar-gutter)

## Examples

The examples below show how the different values for the `scrollbar-gutter` property would affect a scrollable `div` element (`.container`) with one or more paragraphs contained within.

> [!NOTE]
> In the images for the examples, the user's system settings are set to classic scrollbars (always shown).

### Example 1

Prevent unneeded layout changes as the content growing or shrinking causes the scrollbar to appear/disappear, a space is reserved for it.

```css
.container {
  scrollbar-gutter: stable;
}
```

[Source image: A containing div element with a paragraph of text inside and a space to the right where the scrollbar is](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scrollbar-gutter/stable-no-scroll.png)

### Example 2

Add symmetric spacing to both sides of the box so the content is centered:

```css
.container {
  scrollbar-gutter: stable both-edges;
}
```

[Source image: A containing div element with a paragraph of text inside, a space to the right where the scrollbar is and a matching empty space to the left](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scrollbar-gutter/stable-both-edges.png)

### Example 3

Align the contents of a non-scrolling element and a scrolling one adjacent to it:
This example shows two divs side by side. The one on the left has no scroll, but the one on the right does. Both have `scrollbar-gutter` applied, which also reserves space for the div on the left which doesn't have scrollable content. This is a good technique to use to keep the width of content consistent.

```css
.container1 {
  overflow: hidden;
  scrollbar-gutter: stable;
}

.container2 {
  scrollbar-gutter: stable;
}
```

[Source image: Two adjacent divs containing text, both with space for a scrollbar](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scrollbar-gutter/side-by-side.png)

### Overlay scrollbars

For reference, this image shows the same div as above, but with the user's system settings set to overlay scrollbars. Note here the scrollbar will only show when the user is scrolling and on top of the content, so no space is reserved for it and the `scrollbar-gutter` property has no effect.

[Source image: One div with text, no visible scrollbar](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scrollbar-gutter/for-ref-no-scroll.png)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scrollbar-gutter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scrollbar-gutter)

## See also

- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module
- [CSS scrollbars styling](Web-CSS-Guides-Scrollbars_styling--60180768a3.md) module
- [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow)
- [scrollbar-width](Web-CSS-Reference-Properties-scrollbar-width--8d92951414.md)
- [scrollbar-color](Web-CSS-Reference-Properties-scrollbar-color--f2fa1cd00c.md)
