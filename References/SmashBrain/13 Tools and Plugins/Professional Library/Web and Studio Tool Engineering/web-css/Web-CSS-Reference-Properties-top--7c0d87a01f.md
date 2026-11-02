---
title: MDN — `top` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/top
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bb429a6dba57c7bbe880fc5e00d22212815d4874ded399ff8700ca4cd25e509f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 555
---

# MDN — `top` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) · [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) · [`bottom` CSS property](Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md) · [`left` CSS property](Web-CSS-Reference-Properties-left--07d3f9e195.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/top) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/top/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/top/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.top`

## Reference text

The **`top`** [CSS](Web-CSS--2f6ea8623d.md) property sets the vertical position of a [positioned element](Web-CSS-Reference-Properties-position--eb23718820.md). This [inset property](https://developer.mozilla.org/en-US/docs/Glossary/inset%20properties) has no effect on non-positioned elements.

[MDN InteractiveExample — CSS Demo: top](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/top)

```css interactive-example-choice
top: 0;
```

```css interactive-example-choice
top: 4em;
```

```css interactive-example-choice
top: 10%;
```

```css interactive-example-choice
top: 20px;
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

The effect of `top` depends on how the element is positioned (i.e., the value of the [position](Web-CSS-Reference-Properties-position--eb23718820.md) property):

- When `position` is set to `absolute` or `fixed`, the `top` property specifies the distance between the element's outer margin of the top edge and the inner border of the top edge of its containing block, or, in the case of [anchor positioned elements](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) when the [anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md) function is used within the value, relative to the specified [`<anchor-side>`](Web-CSS-Reference-Values-anchor--2ea48a8528.md) edge. The `top` property is [compatible](Web-CSS-Reference-Values-anchor--2ea48a8528.md) with the `top`, `bottom`, `start`, `end`, `self-start`, `self-end`, `center`, and `<percentage>` values.
- When `position` is set to `relative`, the `top` property specifies the distance the element's top edge is moved below its normal position.
- When `position` is set to `sticky`, the `top` property is used to compute the sticky-constraint rectangle.
- When `position` is set to `static`, the `top` property has _no effect_.

When both `top` and [bottom](Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md) values are specified, there are three different cases:

- If `position` is set to `absolute` or `fixed` and [height](Web-CSS-Reference-Properties-height--40f535d07f.md) is unspecified (either `auto` or `100%`), both the `top` and `bottom` values are respected.
- If `position` is set to `relative` or `height` is constrained, the `top` property takes precedence and the `bottom` property is ignored.
- If `position` is set to `sticky`, both `top` and `bottom` values are considered. This means that a sticky element can potentially move up and down within its containing block based on the values of these two properties as long as the element's position box remains contained within its containing block.

## Syntax

```css
/* <length> values */
top: 3px;
top: 2.4em;
top: anchor(bottom);
top: anchor-size(--my-anchor self-block, 10%);

/* <percentage>s of the height of the containing block */
top: 10%;

/* Keyword value */
top: auto;

/* Global values */
top: inherit;
top: initial;
top: revert;
top: revert-layer;
top: unset;
```

### Values

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : A negative, null, or positive [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md):
    - for _absolutely positioned elements_, it represents the distance to the top edge of the containing block.
    - for _anchor-positioned elements_, the [anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md) function resolves to a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) value relative to the position of the associated _anchor element_'s top or bottom edge (see [Using inset properties with `anchor()` function values](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md)), and the [anchor-size()](Web-CSS-Reference-Values-anchor-size--f8d37e872b.md) function resolves to a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) value relative to the associated anchor element's width or height (see [Setting element position based on anchor size](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md)).
    - for _relatively positioned elements_, it represents the distance that the element is moved below its normal position.

- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : A [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) of the containing block's height.
- `auto`
  - : Specifies that:
    - for _absolutely positioned elements_, the position of the element is based on the [bottom](Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md) property, while `height: auto` is treated as a height based on the content; or if `bottom` is also `auto`, the element is positioned where it should vertically be positioned if it were a static element.
    - for _relatively positioned elements_, the distance of the element from its normal position is based on the [bottom](Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md) property; or if `bottom` is also `auto`, the element is not moved vertically at all.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/top)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/top)

## Examples

### A positioned element set 10% from the top

```css
body {
  background: beige;
}

div {
  position: absolute;
  top: 10%;
  right: 40%;
  bottom: 20%;
  left: 15%;
  background: gold;
  border: 1px solid blue;
}
```

```html
<div>The size of this content is determined by the position of its edges.</div>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/top)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/top)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/top)

## See also

- [bottom](Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md), [left](Web-CSS-Reference-Properties-left--07d3f9e195.md), and [right](Web-CSS-Reference-Properties-right--3a0610df33.md)
- [inset](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md) shorthand
- [inset-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-start), [inset-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-end), [inset-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-start), and [inset-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-end)
- [inset-block](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block) and [inset-inline](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline) shorthands
- [position](Web-CSS-Reference-Properties-position--eb23718820.md)
- [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) module
