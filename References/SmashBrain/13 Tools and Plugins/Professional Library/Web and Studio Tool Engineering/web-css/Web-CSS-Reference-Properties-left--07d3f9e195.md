---
title: MDN — `left` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/left
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 27efd56b09a516048630f18e3f35483810e39109570d2b9b74b49a65087586a0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 541
---

# MDN — `left` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) · [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) · [`bottom` CSS property](Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md) · [`position` CSS property](Web-CSS-Reference-Properties-position--eb23718820.md) · [`right` CSS property](Web-CSS-Reference-Properties-right--3a0610df33.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/left) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/left/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/left/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.left`

## Reference text

The **`left`** [CSS](Web-CSS--2f6ea8623d.md) property participates in specifying the horizontal position of a [positioned element](Web-CSS-Reference-Properties-position--eb23718820.md). This [inset property](https://developer.mozilla.org/en-US/docs/Glossary/inset%20properties) has no effect on non-positioned elements.

[MDN InteractiveExample — CSS Demo: left](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/left)

```css interactive-example-choice
left: 0;
```

```css interactive-example-choice
left: 4em;
```

```css interactive-example-choice
left: 10%;
```

```css interactive-example-choice
left: 20px;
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
left: 3px;
left: 2.4em;
left: anchor(--my-anchor 50%);
left: calc(anchor-size(--my-anchor inline, 100px) * 2);

/* <percentage>s of the width of the containing block */
left: 10%;

/* Keyword value */
left: auto;

/* Global values */
left: inherit;
left: initial;
left: revert;
left: revert-layer;
left: unset;
```

### Values

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : A negative, null, or positive [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md):
    - for _absolutely positioned elements_, it represents the distance to the left edge of the containing block.
    - for _anchor-positioned elements_, the [anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md) function resolves to a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) value relative to the position of the associated _anchor element_'s left or right edge (see [Using inset properties with `anchor()` function values](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md)), and the [anchor-size()](Web-CSS-Reference-Values-anchor-size--f8d37e872b.md) function resolves to a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) value relative to the associated anchor element's width or height (see [Setting element position based on anchor size](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md)).
    - for _relatively positioned elements_, it represents the distance that the element is moved to the right of its normal position.

- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : A [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) of the containing block's width.
- `auto`
  - : Specifies that:
    - for _absolutely positioned elements_, the position of the element is based on the [right](Web-CSS-Reference-Properties-right--3a0610df33.md) property, while `width: auto` is treated as a width based on the content; or if `right` is also `auto`, the element is positioned where it should horizontally be positioned if it were a static element.
    - for _relatively positioned elements_, the distance of the element from its normal position is based on the [right](Web-CSS-Reference-Properties-right--3a0610df33.md) property; or if `right` is also `auto`, the element is not moved horizontally at all.

## Description

The effect of `left` depends on how the element is positioned (i.e., the value of the [position](Web-CSS-Reference-Properties-position--eb23718820.md) property):

- When `position` is set to `absolute` or `fixed`, the `left` property specifies the distance between the element's outer margin of left edge and the inner border of left edge of its containing block. (The containing block is the ancestor to which the element is relatively positioned.) If the positioned element has an associated [_anchor element_](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md), and the property value includes an [anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md) function, `left` positions the left edge of the positioned element relative to the position of the specified [`<anchor-side>`](Web-CSS-Reference-Values-anchor--2ea48a8528.md) edge. The `left` property is [compatible](Web-CSS-Reference-Values-anchor--2ea48a8528.md) with the `left`, `right`, `start`, `end`, `self-start`, `self-end`, `center`, and `<percentage>` values.
- When `position` is set to `relative`, the `left` property specifies the distance the element's left edge is moved to the right from its normal position.
- When `position` is set to `sticky`, the `left` property is used to compute the sticky-constraint rectangle.
- When `position` is set to `static`, the `left` property has _no effect_.

When both `left` and [right](Web-CSS-Reference-Properties-right--3a0610df33.md) are defined, and width constraints don't prevent it, the element will stretch to satisfy both. If the element cannot stretch to satisfy both, the position of the element is _overspecified_. When this is the case, the `left` value has precedence when the container is left-to-right; the `right` value has precedence when the container is right-to-left.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/left)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/left)

## Examples

### Positioning elements

#### HTML

```html
<div id="wrap">
  <div id="example_1">
    <pre>
      position: absolute;
      left: 20px;
      top: 20px;
    </pre>
    <p>
      The only containing element for this div is the main window, so it
      positions itself in relation to it.
    </p>
  </div>

  <div id="example_2">
    <pre>
      position: relative;
      top: 0;
      right: 0;
    </pre>
    <p>Relative position in relation to its siblings.</p>
  </div>

  <div id="example_3">
    <pre>
      float: right;
      position: relative;
      top: 20px;
      left: 20px;
    </pre>
    <p>Relative to its sibling div above, but removed from flow of content.</p>

    <div id="example_4">
      <pre>
        position: absolute;
        bottom: 10px;
        right: 20px;
      </pre>
      <p>Absolute position inside of a parent with relative position</p>
    </div>

    <div id="example_5">
      <pre>
        position: absolute;
        right: 0;
        left: 0;
        top: 200px;
      </pre>
      <p>Absolute position with both left and right declared</p>
    </div>
  </div>
</div>
```

#### CSS

```css
#wrap {
  width: 700px;
  margin: 0 auto;
  background: #5c5c5c;
}

pre {
  white-space: pre-line;
  word-wrap: break-word;
}

#example_1 {
  width: 200px;
  height: 200px;
  position: absolute;
  left: 20px;
  top: 20px;
  background-color: #d8f5ff;
}

#example_2 {
  width: 200px;
  height: 200px;
  position: relative;
  top: 0;
  right: 0;
  background-color: #c1ffdb;
}
#example_3 {
  width: 600px;
  height: 400px;
  position: relative;
  top: 20px;
  left: 20px;
  background-color: #ffd7c2;
}

#example_4 {
  width: 200px;
  height: 200px;
  position: absolute;
  bottom: 10px;
  right: 20px;
  background-color: #ffc7e4;
}
#example_5 {
  position: absolute;
  right: 0;
  left: 0;
  top: 100px;
  background-color: #d7ffc2;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/left)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/left)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/left)

## See also

- [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md), [bottom](Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md), and [right](Web-CSS-Reference-Properties-right--3a0610df33.md)
- [inset](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md) shorthand
- [inset-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-start), [inset-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-end), [inset-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-start), and [inset-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-end)
- [inset-block](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block) and [inset-inline](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline) shorthands
- [position](Web-CSS-Reference-Properties-position--eb23718820.md)
- [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) module
