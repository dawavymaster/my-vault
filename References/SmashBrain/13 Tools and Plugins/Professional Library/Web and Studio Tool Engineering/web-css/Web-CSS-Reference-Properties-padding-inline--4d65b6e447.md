---
title: MDN — `padding-inline` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3dbc59c2023962f4d8fc69a3b29f04f045f618f1a585f37b68cd708681b6617e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 212
---

# MDN — `padding-inline` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [Layout and the containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md) · [CSS logical properties and values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) · [`direction` CSS property](Web-CSS-Reference-Properties-direction--2b4002ad01.md) · [`padding-bottom` CSS property](Web-CSS-Reference-Properties-padding-bottom--19b800ee06.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/padding-inline/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/padding-inline/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.padding-inline`

## Reference text

The **`padding-inline`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property defines the logical inline start and end padding of an element, which maps to physical padding properties depending on the element's writing mode, directionality, and text orientation.

[MDN InteractiveExample — CSS Demo: padding-inline](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline)

```css interactive-example-choice
padding-inline: 5% 10%;
writing-mode: horizontal-tb;
```

```css interactive-example-choice
padding-inline: 15px 40px;
writing-mode: vertical-rl;
```

```css interactive-example-choice
padding-inline: 5% 20%;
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

## Constituent properties

This property is a shorthand for the following CSS properties:

- [padding-inline-end](Web-CSS-Reference-Properties-padding-inline-end--aab9eb0d11.md)
- [padding-inline-start](Web-CSS-Reference-Properties-padding-inline-start--422fd31bc2.md)

## Syntax

```css
/* <length> values */
padding-inline: 10px 20px; /* An absolute length */
padding-inline: 1em 2em; /* relative to the text size */
padding-inline: 10px; /* sets both start and end values */

/* <percentage> values */
padding-inline: 5% 2%; /* relative to the nearest block container's width */

/* Global values */
padding-inline: inherit;
padding-inline: initial;
padding-inline: revert;
padding-inline: revert-layer;
padding-inline: unset;
```

The `padding-inline` property may be specified with one or two values. If one value is given, it is used as the value for both [padding-inline-start](Web-CSS-Reference-Properties-padding-inline-start--422fd31bc2.md) and [padding-inline-end](Web-CSS-Reference-Properties-padding-inline-end--aab9eb0d11.md). If two values are given, the first is used for [padding-inline-start](Web-CSS-Reference-Properties-padding-inline-start--422fd31bc2.md) and the second for [padding-inline-end](Web-CSS-Reference-Properties-padding-inline-end--aab9eb0d11.md).

### Values

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : The size of the padding as a fixed value. Must be non-negative.
- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : The size of the padding as a percentage, relative to the inline size (_width_ in a horizontal language, defined by [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)) of the [containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md). Must be non-negative.

## Description

The padding values specified by `padding-inline` can be equivalent to the [padding-top](Web-CSS-Reference-Properties-padding-top--ed942fb9ca.md) and [padding-bottom](Web-CSS-Reference-Properties-padding-bottom--19b800ee06.md) properties or the [padding-right](Web-CSS-Reference-Properties-padding-right--b9df97082f.md) and [padding-left](Web-CSS-Reference-Properties-padding-left--372154fb8f.md) properties, depending on the values defined for [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md), and [text-orientation](Web-CSS-Reference-Properties-text-orientation--583f162597.md).

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline)

## Examples

### Setting inline padding for vertical text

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
  writing-mode: vertical-rl;
  padding-inline: 20px 40px;
  background-color: #c8c800;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-inline)

## See also

- [CSS Logical Properties and Values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md)
- The mapped physical properties: [padding-top](Web-CSS-Reference-Properties-padding-top--ed942fb9ca.md), [padding-right](Web-CSS-Reference-Properties-padding-right--b9df97082f.md), [padding-bottom](Web-CSS-Reference-Properties-padding-bottom--19b800ee06.md), and [padding-left](Web-CSS-Reference-Properties-padding-left--372154fb8f.md)
- [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md), [text-orientation](Web-CSS-Reference-Properties-text-orientation--583f162597.md)
