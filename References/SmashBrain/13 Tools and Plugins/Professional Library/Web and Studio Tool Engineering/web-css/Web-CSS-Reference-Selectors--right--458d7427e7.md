---
title: MDN — `:right` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:right
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 70761e69f2837bcecec02fe545f87109b5272321615ab4099aa2b6945476fcb0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 155
---

# MDN — `:right` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [At-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) · [`@page` CSS at-rule](Web-CSS-Reference-At-rules--page--b685b777e3.md) · [`background` CSS property](Web-CSS-Reference-Properties-background--4ffa7cb394.md) · [`border` CSS property](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) · [`margin` CSS property](Web-CSS-Reference-Properties-margin--6cbf8101cb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:right) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_right/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_right/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.right`

## Reference text

The **`:right`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md), used with the [@page](Web-CSS-Reference-At-rules--page--b685b777e3.md) [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md), represents all right-hand pages of a printed document.

```css
/* Selects any right-hand pages when printing */
@page :right {
  margin: 2in 3in;
}
```

Whether a given page is "left" or "right" is determined by the major writing direction of the document. For example, if the first page has a major writing direction of left-to-right then it will be a `:right` page; if it has a major writing direction of right-to-left then it will be a [:left](Web-CSS-Reference-Selectors--left--b7f6ae1771.md) page.

> [!NOTE]
> This pseudo-class can be used to change only the [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md), [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md), [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md), and [background](Web-CSS-Reference-Properties-background--4ffa7cb394.md) properties of the _page box_. All other properties will be ignored, and only the page box, not the document content on the page, will be affected.

## Syntax

```css
:right {
  /* ... */
}
```

## Examples

### Setting margins for right-hand pages

```css
@page :right {
  margin: 2in 3in;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:right)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:right)

## See also

- [@page](Web-CSS-Reference-At-rules--page--b685b777e3.md)
- Other page-related pseudo-classes: [:first](https://developer.mozilla.org/en-US/docs/Web/CSS/:first), [:left](Web-CSS-Reference-Selectors--left--b7f6ae1771.md)
