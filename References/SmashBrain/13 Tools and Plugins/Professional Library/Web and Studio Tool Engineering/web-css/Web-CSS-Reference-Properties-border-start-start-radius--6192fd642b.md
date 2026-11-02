---
title: MDN — `border-start-start-radius` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-start-start-radius
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8111c2ac39da5f7a2569c39abbb2d516f4429af3af328ab46c29d794d79c38c2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 199
---

# MDN — `border-start-start-radius` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS logical properties and values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) · [CSS writing modes](Web-CSS-Guides-Writing_modes--02f6b2e351.md) · [`border-top-left-radius` CSS property](Web-CSS-Reference-Properties-border-top-left-radius--83168e1540.md) · [`direction` CSS property](Web-CSS-Reference-Properties-direction--2b4002ad01.md) · [`text-orientation` CSS property](Web-CSS-Reference-Properties-text-orientation--583f162597.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-start-start-radius) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/border-start-start-radius/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/border-start-start-radius/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.border-start-start-radius`

## Reference text

The **`border-start-start-radius`** [CSS](Web-CSS--2f6ea8623d.md) property defines a logical border radius on an element, which maps to a physical border radius that depends on the element's [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md), and [text-orientation](Web-CSS-Reference-Properties-text-orientation--583f162597.md). This is useful when building styles to work regardless of the [text orientation](Web-CSS-Reference-Properties-text-orientation--583f162597.md) and [writing mode](Web-CSS-Guides-Writing_modes--02f6b2e351.md).

This property affects the corner between the block-start and the inline-start sides of the element. For instance, in a `horizontal-tb` writing mode with `ltr` direction, it corresponds to the [border-top-left-radius](Web-CSS-Reference-Properties-border-top-left-radius--83168e1540.md) property.

[MDN InteractiveExample — CSS Demo: border-start-start-radius](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-start-start-radius)

```css interactive-example-choice
border-start-start-radius: 80px 80px;
```

```css interactive-example-choice
border-start-start-radius: 250px 100px;
direction: rtl;
```

```css interactive-example-choice
border-start-start-radius: 50%;
writing-mode: vertical-lr;
```

```css interactive-example-choice
border-start-start-radius: 50%;
writing-mode: vertical-rl;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="transition-all" id="example-element">
    This is a box with a top left rounded corner.
  </div>
</section>
```

```css interactive-example
#example-element {
  width: 80%;
  height: 80%;
  display: flex;
  justify-content: center;
  flex-direction: column;
  background-color: #5b6dcd;
  color: white;
  padding: 10px;
}
```

## Syntax

```css
/* <length> values */
/* With one value the corner will be a circle */
border-start-start-radius: 10px;
border-start-start-radius: 1em;

/* With two values the corner will be an ellipse */
border-start-start-radius: 1em 2em;

/* Global values */
border-start-start-radius: inherit;
border-start-start-radius: initial;
border-start-start-radius: revert;
border-start-start-radius: revert-layer;
border-start-start-radius: unset;
```

### Values

- `<length-percentage>`
  - : Denotes the size of the circle radius or the semi-major and semi-minor axes of the ellipse. As absolute length it can be expressed in any unit allowed by the CSS [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) data type. Percentages for the horizontal axis refer to the width of the box, percentages for the vertical axis refer to the height of the box. Negative values are invalid.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-start-start-radius)

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-start-start-radius)

## Examples

### Border radius with vertical text

#### HTML

```html
<div>
  <p class="exampleText">Example</p>
</div>
```

#### CSS

```css
div {
  background-color: rebeccapurple;
  width: 120px;
  height: 120px;
  border-start-start-radius: 10px;
}

.exampleText {
  writing-mode: vertical-rl;
  padding: 10px;
  background-color: white;
  border-start-start-radius: 10px;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-start-start-radius)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-start-start-radius)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-start-start-radius)

## See also

- [CSS Logical Properties and Values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md)
- The mapped physical property: [border-top-left-radius](Web-CSS-Reference-Properties-border-top-left-radius--83168e1540.md)
- [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md), [text-orientation](Web-CSS-Reference-Properties-text-orientation--583f162597.md)
