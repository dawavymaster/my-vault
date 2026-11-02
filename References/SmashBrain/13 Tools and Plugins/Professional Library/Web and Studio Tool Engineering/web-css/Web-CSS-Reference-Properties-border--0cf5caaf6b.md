---
title: MDN — `border` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d2ca945d705c127f1cd1683935544ae54329a12d24f198a53ee6713bca04f68d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 364
---

# MDN — `border` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Backgrounds and borders](../learn_web_development/Learn_web_development-Core-Styling_basics-Backgrounds_and_borders--44e76ae51d.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [`border-block-start` CSS property](Web-CSS-Reference-Properties-border-block-start--f10fa38622.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/border/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/border/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.border`

## Reference text

The **`border`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property sets an element's border. It sets the values of [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md), [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md), and [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md).

[MDN InteractiveExample — CSS Demo: border](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border)

```css interactive-example-choice
border: solid;
```

```css interactive-example-choice
border: dashed red;
```

```css interactive-example-choice
border: 1rem solid;
```

```css interactive-example-choice
border: thick double #32a1ce;
```

```css interactive-example-choice
border: 4mm ridge rgb(211 220 50 / 0.6);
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
}
```

## Constituent properties

This property is a shorthand for the following CSS properties:

- [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md)
- [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md)
- [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md)

### Reset-only sub-properties

This property resets the following CSS properties to their initial values:

- [border-image-outset](Web-CSS-Reference-Properties-border-image-outset--f90ba8993d.md)
- [border-image-repeat](Web-CSS-Reference-Properties-border-image-repeat--477e488f17.md)
- [border-image-slice](Web-CSS-Reference-Properties-border-image-slice--81ab40657b.md)
- [border-image-source](https://developer.mozilla.org/en-US/docs/Web/CSS/border-image-source)
- [border-image-width](Web-CSS-Reference-Properties-border-image-width--53b9629073.md)

## Syntax

```css
/* style */
border: solid;

/* width | style */
border: 2px dotted;

/* style | color */
border: outset #ff3333;

/* width | style | color */
border: medium dashed green;

/* Global values */
border: inherit;
border: initial;
border: revert;
border: revert-layer;
border: unset;
```

### Values

This property is specified as a space-separated list of one to three of the following values:

- `<line-width>`
  - : Sets the thickness of the border. Defaults to `medium` if absent. See [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md).
- [&lt;line-style&gt;](Web-CSS-Reference-Values-line-style--96012eb5b5.md)
  - : Sets the style of the border. Defaults to `none` if absent. See [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md).
- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
  - : Sets the color of the border. Defaults to `currentColor` if absent. See [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md).

## Description

The `border` shorthand property sets the width, style, and color of all four sides of an element's border. It is specified using one, two, or all three of the component property values, in any order.

Any omitted sub-values are set to their [initial value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md). For a border to be displayed, the `<line-style>` component must be set because the style defaults to `none`.

Importantly, `border` cannot be used to specify a custom value for [border-image](Web-CSS-Reference-Properties-border-image--3ca1c6146d.md), but instead sets it to its initial value, i.e., `none`.

The `border` shorthand is especially useful when you want all four borders to be the same. To make them different from each other, however, you can use the longhand [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md), [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md), and [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md) properties, which accept different values for each side. Alternatively, you can target one border at a time with the physical (e.g., [border-top](Web-CSS-Reference-Properties-border-top--07fd6388c7.md) ) and logical (e.g., [border-block-start](Web-CSS-Reference-Properties-border-block-start--f10fa38622.md)) border properties.

### Borders vs. outlines

Borders and [outlines](Web-CSS-Reference-Properties-outline--293c0829fe.md) are very similar. However, outlines differ from borders in the following ways:

- Outlines never take up space, as they are drawn outside of an element's content.
- According to the spec, outlines don't have to be rectangular, although they usually are.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border)

## Examples

### Setting a pink outset border

#### HTML

```html
<div>I have a border, an outline, and a box shadow! Amazing, isn't it?</div>
```

#### CSS

```css
div {
  border: 0.5rem outset pink;
  outline: 0.5rem solid khaki;
  box-shadow: 0 0 0 2rem skyblue;
  border-radius: 12px;
  font: bold 1rem sans-serif;
  margin: 2rem;
  padding: 1rem;
  outline-offset: 0.5rem;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border)

## See also

- [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md)
- [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md)
- [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md)
- [outline](Web-CSS-Reference-Properties-outline--293c0829fe.md)
- [Backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md)
- [Learn CSS: Backgrounds and borders](../learn_web_development/Learn_web_development-Core-Styling_basics-Backgrounds_and_borders--44e76ae51d.md)
