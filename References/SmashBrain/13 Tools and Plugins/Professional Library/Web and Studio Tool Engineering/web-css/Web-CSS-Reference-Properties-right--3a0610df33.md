---
title: MDN — `right` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/right
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 37d755d6992c3f1083123eaf6eb1ad8c87bb43fab914dd97220be35001f12704
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 626
---

# MDN — `right` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) · [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) · [`bottom` CSS property](Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md) · [`left` CSS property](Web-CSS-Reference-Properties-left--07d3f9e195.md) · [`position` CSS property](Web-CSS-Reference-Properties-position--eb23718820.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/right) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/right/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/right/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.right`

## Reference text

The **`right`** [CSS](Web-CSS--2f6ea8623d.md) property participates in specifying the horizontal position of a [positioned element](Web-CSS-Reference-Properties-position--eb23718820.md). This [inset property](https://developer.mozilla.org/en-US/docs/Glossary/inset%20properties) has no effect on non-positioned elements.

[MDN InteractiveExample — CSS Demo: right](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/right)

```css interactive-example-choice
right: 0;
```

```css interactive-example-choice
right: 4em;
```

```css interactive-example-choice
right: 10%;
```

```css interactive-example-choice
right: 20px;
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
right: 3px;
right: 2.4em;
right: anchor(--my-anchor 50%);
right: anchor-size(--my-anchor height, 65px);

/* <percentage>s of the width of the containing block */
right: 10%;

/* Keyword value */
right: auto;

/* Global values */
right: inherit;
right: initial;
right: revert;
right: revert-layer;
right: unset;
```

### Values

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : A negative, null, or positive [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md):
    - for _absolutely positioned elements_, it represents the distance to the right edge of the containing block.
    - for _anchor-positioned elements_, the [anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md) function resolves to a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) value relative to the position of the associated _anchor element_'s left or right edge (see [Using inset properties with `anchor()` function values](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md)), and the [anchor-size()](Web-CSS-Reference-Values-anchor-size--f8d37e872b.md) function resolves to a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) value relative to the associated anchor element's width or height (see [Setting element position based on anchor size](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md)).
    - for _relatively positioned elements_, it represents the distance that the element is moved to the left of its normal position.

- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : A [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) of the containing block's width.
- `auto`
  - : Specifies that:
    - for _absolutely positioned elements_, the position of the element is based on the [left](Web-CSS-Reference-Properties-left--07d3f9e195.md) property, while `width: auto` is treated as a width based on the content; or if `left` is also `auto`, the element is positioned where it should horizontally be positioned if it were a static element.
    - for _relatively positioned elements_, the distance of the element from its normal position is based on the [left](Web-CSS-Reference-Properties-left--07d3f9e195.md) property; or if `left` is also `auto`, the element is not moved horizontally at all.

## Description

The effect of `right` depends on how the element is positioned (i.e., the value of the [position](Web-CSS-Reference-Properties-position--eb23718820.md) property):

- When `position` is set to `absolute` or `fixed`, the `right` property specifies the distance between the element's outer margin of right edge and the inner border of the right edge of its containing block. If the positioned element has an associated [_anchor element_](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md), and the property value includes an [anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md) function, `right` positions the right edge of the positioned element relative to the specified [`<anchor-side>`](Web-CSS-Reference-Values-anchor--2ea48a8528.md) edge. The `right` property is [compatible](Web-CSS-Reference-Values-anchor--2ea48a8528.md) with the `left`, `right`, `start`, `end`, `self-start`, `self-end`, `center`, and `<percentage>` values.
- When `position` is set to `relative`, the `right` property specifies the distance the element's right edge is moved to the left from its normal position.
- When `position` is set to `sticky`, the `right` property is used to compute the sticky-constraint rectangle.
- When `position` is set to `static`, the `right` property has _no effect_.

When both [left](Web-CSS-Reference-Properties-left--07d3f9e195.md) and `right` are defined, if not prevented from doing so by other properties, the element will stretch to satisfy both. If the element cannot stretch to satisfy both — for example, if a `width` is declared — the position of the element is _over-constrained_. When this is the case, the `left` value has precedence when the container is left-to-right; the `right` value has precedence when the container is right-to-left.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/right)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/right)

## Examples

### Absolute and relative positioning using right

#### HTML

```html
<div id="relative">Relatively positioned</div>
<div id="absolute">Absolutely positioned</div>
```

#### CSS

```css
#relative {
  width: 100px;
  height: 100px;
  background-color: #ffc7e4;
  position: relative;
  top: 20px;
  left: 20px;
}

#absolute {
  width: 100px;
  height: 100px;
  background-color: #ffd7c2;
  position: absolute;
  bottom: 10px;
  right: 20px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/right)

### Declaring both left and right

When both `left` and `right` are declared, the element will stretch to meet both, unless other constraints prevent it from doing so. If the element will not stretch or shrink to meet both. When the position of the element is _overspecified_, the precedence is based on the container's direction: The `left` will take precedence if the container's direction is left-to-right. The `right` will take precedence if the container's direction is right-to-left.

#### HTML

```html
<div id="parent">
  Parent
  <div id="noWidth">No width</div>
  <div id="width">width: 100px</div>
</div>
```

#### CSS

```css
div {
  outline: 1px solid #cccccc;
}
#parent {
  width: 200px;
  height: 200px;
  background-color: #ffc7e4;
  position: relative;
}
/* declare both a left and a right */
#width,
#noWidth {
  background-color: #c2ffd7;
  position: absolute;
  left: 0;
  right: 0;
}
/* declare a width */
#width {
  width: 100px;
  top: 60px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/right)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/right)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/right)

## See also

- [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md), [bottom](Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md), and [left](Web-CSS-Reference-Properties-left--07d3f9e195.md)
- [inset](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md) shorthand
- [inset-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-start), [inset-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-end), [inset-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-start), and [inset-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-end)
- [inset-block](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block) and [inset-inline](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline) shorthands
- [position](Web-CSS-Reference-Properties-position--eb23718820.md)
- [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) module
