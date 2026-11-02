---
title: MDN — `bottom` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/bottom
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3a00dc2a79480d585deeed7c89bab779d0b9e5807875ebd64c3dec9e5931bfc9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 531
---

# MDN — `bottom` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) · [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) · [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md) · [`left` CSS property](Web-CSS-Reference-Properties-left--07d3f9e195.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/bottom) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/bottom/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/bottom/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.bottom`

## Reference text

The **`bottom`** [CSS](Web-CSS--2f6ea8623d.md) property participates in setting the vertical position of a [positioned element](Web-CSS-Reference-Properties-position--eb23718820.md). This [inset property](https://developer.mozilla.org/en-US/docs/Glossary/inset%20properties) has no effect on non-positioned elements.

[MDN InteractiveExample — CSS Demo: bottom](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/bottom)

```css interactive-example-choice
bottom: 0;
```

```css interactive-example-choice
bottom: 4em;
```

```css interactive-example-choice
bottom: 10%;
```

```css interactive-example-choice
bottom: 20px;
```

```html interactive-example
<section id="default-example">
  <div class="example-container">
    <div id="example-element">I am absolutely positioned.</div>
    <p>
      As much mud in the streets as if the waters had but newly retired from the
      face of the earth, and it would not be wonderful to meet a Megalosaurus,
      forty feet long or so, waddling like an elephantine lizard up Holborn
      Hill.
    </p>
  </div>
</section>
```

```css interactive-example
.example-container {
  border: 0.75em solid;
  padding: 0.75em;
  text-align: left;
  position: relative;
  width: 100%;
  min-height: 200px;
}

#example-element {
  background-color: #264653;
  border: 4px solid #ffb500;
  color: white;
  position: absolute;
  width: 140px;
  height: 60px;
}
```

## Syntax

```css
/* <length> values */
bottom: 3px;
bottom: 2.4em;
bottom: calc(anchor(--my-anchor 50%) + 5px);
bottom: anchor-size(width);

/* <percentage>s of the height of the containing block */
bottom: 10%;

/* Keyword value */
bottom: auto;

/* Global values */
bottom: inherit;
bottom: initial;
bottom: revert;
bottom: revert-layer;
bottom: unset;
```

### Values

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : A negative, null, or positive [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md):
    - for _absolutely positioned elements_, it represents the distance to the bottom edge of the containing block.
    - for _relatively positioned elements_, it represents the distance that the element is moved above its normal position.
    - for _anchor-positioned elements_, the [anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md) function resolves to a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) value relative to the position of the associated _anchor element_'s top or bottom edge (see [Using inset properties with `anchor()` function values](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md)), and the [anchor-size()](Web-CSS-Reference-Values-anchor-size--f8d37e872b.md) function resolves to a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) value relative to the associated anchor element's width or height (see [Setting element position based on anchor size](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md)).

- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : A [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) of the containing block's height.
- `auto`
  - : Specifies that:
    - for _absolutely positioned elements_, the position of the element is based on the [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md) property, while `height: auto` is treated as a height based on the content; or if `top` is also `auto`, the element is positioned where it should vertically be positioned if it were a static element.
    - for _relatively positioned elements_, the distance of the element from its normal position is based on the [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md) property; or if `top` is also `auto`, the element is not moved vertically at all.

## Description

The effect of `bottom` depends on how the element is positioned (i.e., the value of the [position](Web-CSS-Reference-Properties-position--eb23718820.md) property):

- When `position` is set to `absolute` or `fixed`, the `bottom` property specifies the distance between the outer edge of the element's [bottom margin](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) and the outer edge of the containing block's bottom padding, or, in the case of [anchor positioned elements](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) when the [anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md) function is used within the value, relative to the position of the specified [`<anchor-side>`](Web-CSS-Reference-Values-anchor--2ea48a8528.md) edge. The `bottom` property is [compatible](Web-CSS-Reference-Values-anchor--2ea48a8528.md) with the `top`, `bottom`, `start`, `end`, `self-start`, `self-end`, `center`, and `<percentage>` values.
- When `position` is set to `relative`, the `bottom` property specifies the distance the element's bottom edge is moved above its normal position.
- When `position` is set to `sticky`, the `bottom` property is used to compute the sticky-constraint rectangle.
- When `position` is set to `static`, the `bottom` property has _no effect_.

When both [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md) and `bottom` are specified, `position` is set to `absolute` or `fixed`, _and_ [height](Web-CSS-Reference-Properties-height--40f535d07f.md) is unspecified (either `auto` or `100%`) both the `top` and `bottom` distances are respected. In all other situations, if [height](Web-CSS-Reference-Properties-height--40f535d07f.md) is constrained in any way or `position` is set to `relative`, the `top` property takes precedence and the `bottom` property is ignored.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/bottom)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/bottom)

## Examples

### Absolute and fixed positioning

This example demonstrates the difference in behavior of the `bottom` property, when [position](Web-CSS-Reference-Properties-position--eb23718820.md) is `absolute` versus `fixed`.

#### HTML

```html
<p>
  This<br />is<br />some<br />tall,<br />tall,<br />tall,<br />tall,<br />tall<br />content.
</p>
<div class="fixed"><p>Fixed</p></div>
<div class="absolute"><p>Absolute</p></div>
```

#### CSS

```css
p {
  font-size: 30px;
  line-height: 2em;
}

div {
  width: 48%;
  text-align: center;
  background: rgb(55 55 55 / 20%);
  border: 1px solid blue;
}

.absolute {
  position: absolute;
  bottom: 0;
  left: 0;
}

.fixed {
  position: fixed;
  bottom: 0;
  right: 0;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/bottom)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/bottom)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/bottom)

## See also

- [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md), [left](Web-CSS-Reference-Properties-left--07d3f9e195.md), and [right](Web-CSS-Reference-Properties-right--3a0610df33.md)
- [inset](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md) shorthand
- [inset-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-start), [inset-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-end), [inset-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-start), and [inset-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-end)
- [inset-block](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block) and [inset-inline](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline) shorthands
- [position](Web-CSS-Reference-Properties-position--eb23718820.md)
- [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) module
