---
title: MDN — `overscroll-behavior-block` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior-block
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 79c982a74bfb35e698acada245536f69722725fa4b73d4d382a585997fbf43c4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 238
---

# MDN — `overscroll-behavior-block` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS overscroll behavior](Web-CSS-Guides-Overscroll_behavior--44ffceddfe.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md) · [`overscroll-behavior` CSS property](Web-CSS-Reference-Properties-overscroll-behavior--6effef8e21.md) · [`overscroll-behavior-inline` CSS property](Web-CSS-Reference-Properties-overscroll-behavior-inline--edfaa1671d.md) · [`overscroll-behavior-x` CSS property](Web-CSS-Reference-Properties-overscroll-behavior-x--59d7c6ae4d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior-block) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/overscroll-behavior-block/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/overscroll-behavior-block/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.overscroll-behavior-block`

## Reference text

The **`overscroll-behavior-block`** [CSS](Web-CSS--2f6ea8623d.md) property sets the browser's behavior when the block direction boundary of a scrolling area is reached.

See [overscroll-behavior](Web-CSS-Reference-Properties-overscroll-behavior--6effef8e21.md) for a full explanation.

## Syntax

```css
/* Keyword values */
overscroll-behavior-block: auto; /* default */
overscroll-behavior-block: chain;
overscroll-behavior-block: contain;
overscroll-behavior-block: none;

/* Global values */
overscroll-behavior-block: inherit;
overscroll-behavior-block: initial;
overscroll-behavior-block: revert;
overscroll-behavior-block: revert-layer;
overscroll-behavior-block: unset;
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

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior-block)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior-block)

## Examples

### Preventing block overscrolling

In this demo we have two block-level boxes, one inside the other. The outer box has a large [height](Web-CSS-Reference-Properties-height--40f535d07f.md) set on it so the page will scroll vertically. The inner box has a small [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) (and `height`) set on it so it sits comfortably inside the viewport, but its content is given a large `height` so it will also scroll vertically.

By default, when the inner box is scrolled and a scroll boundary is reached, the whole page will begin to scroll, which is probably not what we want. To avoid this happening in the block direction, we've set `overscroll-behavior-block: contain` on the inner box.

#### HTML

```html
<main>
  <div>
    <div>
      <p>
        <code>overscroll-behavior-block</code> has been used to make it so that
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
  height: 3000px;
  width: 500px;
  background-color: white;
  background-image: repeating-linear-gradient(
    to bottom,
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
  overscroll-behavior-block: contain;
}

div > div {
  height: 1500px;
  width: 100%;
  background-color: yellow;
  background-image: repeating-linear-gradient(
    to bottom,
    transparent 0px,
    transparent 19px,
    rgb(0 0 0 / 50%) 20px
  );
}

p {
  padding: 10px;
  background-color: rgb(255 0 0 / 50%);
  margin: 0;
  width: 340px;
  position: relative;
  top: 10px;
  left: 10px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior-block)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior-block)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior-block)

## See also

- [overscroll-behavior](Web-CSS-Reference-Properties-overscroll-behavior--6effef8e21.md)
- [overscroll-behavior-x](Web-CSS-Reference-Properties-overscroll-behavior-x--59d7c6ae4d.md)
- [overscroll-behavior-y](Web-CSS-Reference-Properties-overscroll-behavior-y--aa214eaa14.md)
- [overscroll-behavior-inline](Web-CSS-Reference-Properties-overscroll-behavior-inline--edfaa1671d.md)
- [CSS overscroll behavior](Web-CSS-Guides-Overscroll_behavior--44ffceddfe.md) module
