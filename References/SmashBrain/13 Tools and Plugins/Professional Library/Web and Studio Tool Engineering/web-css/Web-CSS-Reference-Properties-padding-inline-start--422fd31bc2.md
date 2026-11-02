---
title: MDN — `padding-inline-start` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline-start
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0a6e53182af02a4e1c6acb00a5f65e55d250a72fc1d4c0ae452e503f4de3b18c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 169
---

# MDN — `padding-inline-start` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Layout and the containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md) · [CSS logical properties and values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) · [`direction` CSS property](Web-CSS-Reference-Properties-direction--2b4002ad01.md) · [`padding-block-end` CSS property](Web-CSS-Reference-Properties-padding-block-end--2e70bc85dc.md) · [`padding-block-start` CSS property](Web-CSS-Reference-Properties-padding-block-start--e69f15182f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline-start) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/padding-inline-start/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/padding-inline-start/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.padding-inline-start`

## Reference text

The **`padding-inline-start`** [CSS](Web-CSS--2f6ea8623d.md) property defines the logical inline start padding of an element, which maps to a physical padding depending on the element's writing mode, directionality, and text orientation.

[MDN InteractiveExample — CSS Demo: padding-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline-start)

```css interactive-example-choice
padding-inline-start: 20px;
writing-mode: horizontal-tb;
```

```css interactive-example-choice
padding-inline-start: 20px;
writing-mode: vertical-rl;
```

```css interactive-example-choice
padding-inline-start: 5em;
writing-mode: horizontal-tb;
direction: rtl;
```

```html interactive-example
<section id="default-example">
  <div class="transition-all" id="example-element">
    <div class="box">
      Far out in the uncharted backwaters of the unfashionable end of the
      western spiral arm of the Galaxy lies a small unregarded yellow sun.
    </div>
  </div>
</section>
```

```css interactive-example
#example-element {
  border: 10px solid #ffc129;
  overflow: hidden;
  text-align: left;
}

.box {
  border: dashed 1px;
  unicode-bidi: bidi-override;
}
```

## Syntax

```css
/* <length> values */
padding-inline-start: 10px; /* An absolute length */
padding-inline-start: 1em; /* A length relative to the text size */

/* <percentage> value */
padding-inline-start: 5%; /* A padding relative to the block container's width */

/* Global values */
padding-inline-start: inherit;
padding-inline-start: initial;
padding-inline-start: revert;
padding-inline-start: revert-layer;
padding-inline-start: unset;
```

### Values

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : The size of the padding as a fixed value. Must be non-negative.
- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : The size of the padding as a percentage, relative to the inline size (_width_ in a horizontal language, defined by [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)) of the [containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md). Must be non-negative.

## Description

The `padding-inline-start` property takes the same values as physical properties such as [padding-top](Web-CSS-Reference-Properties-padding-top--ed942fb9ca.md). However, it can be equivalent to [padding-left](Web-CSS-Reference-Properties-padding-left--372154fb8f.md), [padding-right](Web-CSS-Reference-Properties-padding-right--b9df97082f.md), `padding-top`, or [padding-bottom](Web-CSS-Reference-Properties-padding-bottom--19b800ee06.md) depending on the values set for [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md), and [text-orientation](Web-CSS-Reference-Properties-text-orientation--583f162597.md).

It relates to [padding-block-start](Web-CSS-Reference-Properties-padding-block-start--e69f15182f.md), [padding-block-end](Web-CSS-Reference-Properties-padding-block-end--2e70bc85dc.md), and [padding-inline-end](Web-CSS-Reference-Properties-padding-inline-end--aab9eb0d11.md), which define the other padding values of the element.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline-start)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline-start)

## Examples

### Setting inline start padding for vertical text

#### HTML

```html
<div>
  <p class="exampleText">Example text</p>
</div>
```

#### CSS

```css
div {
  background-color: yellow;
  width: 120px;
  height: 120px;
}

.exampleText {
  writing-mode: vertical-lr;
  padding-inline-start: 20px;
  background-color: #c8c800;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline-start)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline-start)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline-start)

## See also

- [CSS Logical Properties and Values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md)
- The mapped physical properties: [padding-top](Web-CSS-Reference-Properties-padding-top--ed942fb9ca.md), [padding-right](Web-CSS-Reference-Properties-padding-right--b9df97082f.md), [padding-bottom](Web-CSS-Reference-Properties-padding-bottom--19b800ee06.md), and [padding-left](Web-CSS-Reference-Properties-padding-left--372154fb8f.md)
- [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md), [text-orientation](Web-CSS-Reference-Properties-text-orientation--583f162597.md)
