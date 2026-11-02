---
title: MDN — `overscroll-behavior-inline` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior-inline
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 57aba6ccc5eb67764c4f6bb236c17fd5dca6644522797498ec2b9414282bda13
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 238
---

# MDN — `overscroll-behavior-inline` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS overscroll behavior](Web-CSS-Guides-Overscroll_behavior--44ffceddfe.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md) · [`overscroll-behavior` CSS property](Web-CSS-Reference-Properties-overscroll-behavior--6effef8e21.md) · [`overscroll-behavior-block` CSS property](Web-CSS-Reference-Properties-overscroll-behavior-block--467b8a7ea5.md) · [`overscroll-behavior-x` CSS property](Web-CSS-Reference-Properties-overscroll-behavior-x--59d7c6ae4d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior-inline) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/overscroll-behavior-inline/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/overscroll-behavior-inline/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.overscroll-behavior-inline`

## Reference text

The **`overscroll-behavior-inline`** [CSS](Web-CSS--2f6ea8623d.md) property sets the browser's behavior when the inline direction boundary of a scrolling area is reached.

See [overscroll-behavior](Web-CSS-Reference-Properties-overscroll-behavior--6effef8e21.md) for a full explanation.

## Syntax

```css
/* Keyword values */
overscroll-behavior-inline: auto; /* default */
overscroll-behavior-inline: chain;
overscroll-behavior-inline: contain;
overscroll-behavior-inline: none;

/* Global values */
overscroll-behavior-inline: inherit;
overscroll-behavior-inline: initial;
overscroll-behavior-inline: revert;
overscroll-behavior-inline: revert-layer;
overscroll-behavior-inline: unset;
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

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior-inline)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior-inline)

## Examples

### Preventing inline overscrolling

In this demo we have two block-level boxes, one inside the other. The outer box has a large [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) set on it so the page will scroll horizontally. The inner box has a small width (and [height](Web-CSS-Reference-Properties-height--40f535d07f.md)) set on it so it sits comfortably inside the viewport, but its content is given a large width so it will also scroll horizontally.

By default, when the inner box is scrolled and a scroll boundary is reached, the whole page will begin to scroll, which is probably not what we want. To avoid this happening in the inline direction, we've set `overscroll-behavior-inline: contain` on the inner box.

#### HTML

```html
<main>
  <div>
    <div>
      <p>
        <code>overscroll-behavior-inline</code> has been used to make it so that
        when the scroll boundaries of the yellow inner box are reached, the
        whole page does not begin to scroll.
      </p>
    </div>
  </div>
</main>
```

#### CSS

```css
main {
  height: 400px;
  width: 3000px;
  background-color: white;
  background-image: repeating-linear-gradient(
    to right,
    transparent 0px,
    transparent 19px,
    rgb(0 0 0 / 50%) 20px
  );
}

main > div {
  height: 300px;
  width: 400px;
  overflow: auto;
  position: relative;
  top: 50px;
  left: 50px;
  overscroll-behavior-inline: contain;
}

div > div {
  height: 100%;
  width: 1500px;
  background-color: yellow;
  background-image: repeating-linear-gradient(
    to right,
    transparent 0px,
    transparent 19px,
    rgb(0 0 0 / 50%) 20px
  );
}

p {
  padding: 10px;
  background-color: rgb(255 0 0 / 50%);
  margin: 0;
  width: 360px;
  position: relative;
  top: 10px;
  left: 10px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior-inline)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior-inline)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior-inline)

## See also

- [overscroll-behavior](Web-CSS-Reference-Properties-overscroll-behavior--6effef8e21.md)
- [overscroll-behavior-x](Web-CSS-Reference-Properties-overscroll-behavior-x--59d7c6ae4d.md)
- [overscroll-behavior-y](Web-CSS-Reference-Properties-overscroll-behavior-y--aa214eaa14.md)
- [overscroll-behavior-block](Web-CSS-Reference-Properties-overscroll-behavior-block--467b8a7ea5.md)
- [CSS overscroll behavior](Web-CSS-Guides-Overscroll_behavior--44ffceddfe.md) module
