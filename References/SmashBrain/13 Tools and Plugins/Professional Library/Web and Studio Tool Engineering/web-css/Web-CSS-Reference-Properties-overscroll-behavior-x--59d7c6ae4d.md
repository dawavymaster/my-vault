---
title: MDN — `overscroll-behavior-x` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior-x
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7d97488c24817c7b202423d7853d713aae1990aa01c13ff42e3ea4c2de36dabe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 239
---

# MDN — `overscroll-behavior-x` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS overscroll behavior](Web-CSS-Guides-Overscroll_behavior--44ffceddfe.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md) · [`overscroll-behavior` CSS property](Web-CSS-Reference-Properties-overscroll-behavior--6effef8e21.md) · [`overscroll-behavior-block` CSS property](Web-CSS-Reference-Properties-overscroll-behavior-block--467b8a7ea5.md) · [`overscroll-behavior-inline` CSS property](Web-CSS-Reference-Properties-overscroll-behavior-inline--edfaa1671d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior-x) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/overscroll-behavior-x/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/overscroll-behavior-x/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.overscroll-behavior-x`

## Reference text

The **`overscroll-behavior-x`** [CSS](Web-CSS--2f6ea8623d.md) property sets the browser's behavior when the horizontal boundary of a scrolling area is reached.

See [overscroll-behavior](Web-CSS-Reference-Properties-overscroll-behavior--6effef8e21.md) for a full explanation.

## Syntax

```css
/* Keyword values */
overscroll-behavior-x: auto; /* default */
overscroll-behavior-x: chain;
overscroll-behavior-x: contain;
overscroll-behavior-x: none;

/* Global values */
overscroll-behavior-x: inherit;
overscroll-behavior-x: initial;
overscroll-behavior-x: revert;
overscroll-behavior-x: revert-layer;
overscroll-behavior-x: unset;
```

### Values

This property is specified as one of the following keyword values:

- `auto`
  - : Allows the default behavior at a scroll boundary. Scrolling may continue in another scroll container.
- `chain`
  - : Allows scrolling to continue outside the scroll container, but prevents overscroll "bounce" effects.
- `contain`
  - : Prevents scrolling from continuing outside the scroll container. "Bounce" effects may still occur.
- `none`
  - : Prevents scrolling from continuing outside the scroll container and also prevents overscroll "bounce" effects.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior-x)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior-x)

## Examples

### Preventing an underlying element from scrolling horizontally

In our [overscroll-behavior-x example](https://mdn.github.io/css-examples/overscroll-behavior/overscroll-behavior-x) (see [source code](https://github.com/mdn/css-examples/blob/main/overscroll-behavior/overscroll-behavior-x.html) also), we have two block-level boxes, one inside the other. The outer box has a large [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) set on it so the page will scroll horizontally. The inner box has a small width (and [height](Web-CSS-Reference-Properties-height--40f535d07f.md)) set on it so it sits comfortably inside the viewport, but its content is given a large `width` so it will scroll horizontally.

By default, when the inner box is scrolled and a scroll boundary is reached, the whole page will begin to scroll, which is probably not what we want. To avoid this, you can set `overscroll-behavior-x: contain` on the inner box:

```css
main > div {
  height: 300px;
  width: 500px;
  overflow: auto;
  position: relative;
  top: 100px;
  left: 100px;
  overscroll-behavior-x: contain;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior-x)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior-x)

## See also

- [overscroll-behavior](Web-CSS-Reference-Properties-overscroll-behavior--6effef8e21.md)
- [overscroll-behavior-y](Web-CSS-Reference-Properties-overscroll-behavior-y--aa214eaa14.md)
- [overscroll-behavior-inline](Web-CSS-Reference-Properties-overscroll-behavior-inline--edfaa1671d.md)
- [overscroll-behavior-block](Web-CSS-Reference-Properties-overscroll-behavior-block--467b8a7ea5.md)
- [CSS overscroll behavior](Web-CSS-Guides-Overscroll_behavior--44ffceddfe.md) module
