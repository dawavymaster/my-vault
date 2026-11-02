---
title: MDN — `border-block-start` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-block-start
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3f4051211364aaf4003488dc9639720f88eb580783a1da306fcba945faba02cd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 183
---

# MDN — `border-block-start` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [CSS logical properties and values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) · [`border-block-end` CSS property](Web-CSS-Reference-Properties-border-block-end--603f90a41a.md) · [`border-bottom` CSS property](Web-CSS-Reference-Properties-border-bottom--8b6f848171.md) · [`border-inline-end` CSS property](Web-CSS-Reference-Properties-border-inline-end--43b4c2cc49.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-block-start) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/border-block-start/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/border-block-start/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.border-block-start`

## Reference text

The **`border-block-start`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property sets the individual logical block-start border property values in a single place in the style sheet.

[MDN InteractiveExample — CSS Demo: border-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-block-start)

```css interactive-example-choice
border-block-start: solid;
writing-mode: horizontal-tb;
```

```css interactive-example-choice
border-block-start: dashed red;
writing-mode: vertical-rl;
```

```css interactive-example-choice
border-block-start: 1rem solid;
writing-mode: horizontal-tb;
```

```css interactive-example-choice
border-block-start: thick double #32a1ce;
writing-mode: vertical-lr;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="transition-all" id="example-element">
    This is a box with a border around it.
  </div>
</section>
```

```css interactive-example
#example-element {
  background-color: #eeeeee;
  color: darkmagenta;
  padding: 0.75em;
  width: 80%;
  height: 100px;
  unicode-bidi: bidi-override;
}
```

## Constituent properties

This property is a shorthand for the following CSS properties:

- [border-block-start-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-color)
- [border-block-start-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-style)
- [border-block-start-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-width)

## Syntax

```css
border-block-start: 1px;
border-block-start: 2px dotted;
border-block-start: medium dashed blue;

/* Global values */
border-block-start: inherit;
border-block-start: initial;
border-block-start: revert;
border-block-start: revert-layer;
border-block-start: unset;
```

`border-block-start` can be used to set the values for one or more of [border-block-start-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-width), [border-block-start-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-style), and [border-block-start-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-color). The physical border to which it maps depends on the element's writing mode, directionality, and text orientation. It corresponds to the [border-top](Web-CSS-Reference-Properties-border-top--07fd6388c7.md), [border-right](Web-CSS-Reference-Properties-border-right--4eb87e0ae5.md), [border-bottom](Web-CSS-Reference-Properties-border-bottom--8b6f848171.md), or [border-left](Web-CSS-Reference-Properties-border-left--440e8723b7.md) property depending on the values defined for [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md), and [text-orientation](Web-CSS-Reference-Properties-text-orientation--583f162597.md).

Related properties are [border-block-end](Web-CSS-Reference-Properties-border-block-end--603f90a41a.md), [border-inline-start](Web-CSS-Reference-Properties-border-inline-start--49faa0fb13.md), and [border-inline-end](Web-CSS-Reference-Properties-border-inline-end--43b4c2cc49.md), which define the other borders of the element.

### Values

The `border-block-start` is specified with one or more of the following, in any order:

- [&lt;line-width&gt;](Web-CSS-Reference-Values-line-width--a2541619d9.md)
  - : The width of the border. See [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md).
- [&lt;line-style&gt;](Web-CSS-Reference-Values-line-style--96012eb5b5.md)
  - : The line style of the border. See [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md).
- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
  - : The color of the border.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-block-start)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-block-start)

## Examples

### Border with vertical text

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
  border-block-start: 5px dashed blue;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-block-start)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-block-start)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-block-start)

## See also

- [CSS Logical Properties and Values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md)
- This property maps to one of the physical border properties: [border-top](Web-CSS-Reference-Properties-border-top--07fd6388c7.md), [border-right](Web-CSS-Reference-Properties-border-right--4eb87e0ae5.md), [border-bottom](Web-CSS-Reference-Properties-border-bottom--8b6f848171.md), or [border-left](Web-CSS-Reference-Properties-border-left--440e8723b7.md).
- [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md), [text-orientation](Web-CSS-Reference-Properties-text-orientation--583f162597.md)
