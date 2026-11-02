---
title: MDN — `fit-content` CSS keyword
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/fit-content
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 990b14f11311bbc0d4e58d31a0a0ef197ee0d8fb0a4ab6556d988fde693cee7d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 246
---

# MDN — `fit-content` CSS keyword

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md) · [Layout and the containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md) · [`grid-auto-rows` CSS property](Web-CSS-Reference-Properties-grid-auto-rows--e78637bb00.md) · [`grid-template-columns` CSS property](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md) · [`interpolate-size` CSS property](Web-CSS-Reference-Properties-interpolate-size--bb359bfec0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/fit-content) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/fit-content/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/fit-content/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-keyword`
- browser-compat: `css.properties.width.fit-content`

## Reference text

The `fit-content` sizing keyword represents an element size that adapts to its content while staying within the limits of its container.
The keyword ensures that the element is never smaller than its minimum intrinsic size ([min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content)) or larger than its maximum intrinsic size ([max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content)).

> [!NOTE]
> This keyword is different from the [fit-content()](Web-CSS-Reference-Values-fit-content--7f44424aeb.md) function. The function is used for grid track sizing (for example in [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) and [grid-auto-rows](Web-CSS-Reference-Properties-grid-auto-rows--e78637bb00.md)) and for laid-out box sizing for properties such as [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), [height](Web-CSS-Reference-Properties-height--40f535d07f.md), [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md), and [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md).

## Syntax

```css
/* Used in sizing properties */
width: fit-content;
height: fit-content;
inline-size: fit-content;
block-size: fit-content;
```

## Description

This keyword is used with sizing properties such as [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), [height](Web-CSS-Reference-Properties-height--40f535d07f.md), [block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/block-size), [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size), [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md), and [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md). When used on these properties, the calculated size refers to the element's [content box](Web-CSS-Reference-Values-box-edge--682fba4562.md).

When `fit-content` is set, the element grows or shrinks to fit its content, but stops expanding after the relevant dimension reaches the size limit of its container.

The `fit-content` size is calculated using the following formula:

```plain
min(max-content, max(min-content, stretch))
```

where, [`stretch`](Web-CSS-Reference-Properties-width--b5ceaed3be.md) matches the element's [margin box](Web-CSS-Reference-Values-box-edge--682fba4562.md) to the width of its [containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md). The keyword is essentially equivalent to `fit-content(stretch)`.

You can enable animations to and from `fit-content` using the [interpolate-size](Web-CSS-Reference-Properties-interpolate-size--bb359bfec0.md) property and the [calc-size()](Web-CSS-Reference-Values-calc-size--87d27cd3e2.md) function.

## Examples

### Sizing boxes with fit-content

#### HTML

```html
<div class="container">
  <div class="item">Item</div>
  <div class="item">Item with more text in it.</div>
  <div class="item">
    Item with more text in it, hopefully we have added enough text so the text
    will start to wrap.
  </div>
</div>
```

#### CSS

```css
.container {
  border: 2px solid #cccccc;
  padding: 10px;
  width: 20em;
}

.item {
  width: fit-content;
  background-color: #8ca0ff;
  padding: 5px;
  margin-bottom: 1em;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/fit-content)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/fit-content)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/fit-content)

## See also

- Related sizing keywords: [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content), [max-content](https://developer.mozilla.org/en-US/docs/Web/CSS/max-content)
- [CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md) module
