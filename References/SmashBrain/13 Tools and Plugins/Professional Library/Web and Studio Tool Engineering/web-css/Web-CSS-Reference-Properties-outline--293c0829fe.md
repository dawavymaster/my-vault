---
title: MDN — `outline` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/outline
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ae672387ebc2ee40664dbc33a5b626b1b6459381c088cbd2976e15f266c8c32c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 393
---

# MDN — `outline` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [`border` CSS property](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) · [`border-radius` CSS property](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) · [`outline-color` CSS property](Web-CSS-Reference-Properties-outline-color--133091f0ae.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/outline) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/outline/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/outline/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.outline`

## Reference text

The **`outline`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property sets the style, color, and width of an element's outline.

[MDN InteractiveExample — CSS Demo: outline](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/outline)

```css interactive-example-choice
outline: solid;
```

```css interactive-example-choice
outline: dashed red;
```

```css interactive-example-choice
outline: 1rem solid;
```

```css interactive-example-choice
outline: thick double #32a1ce;
```

```css interactive-example-choice
outline: 8px ridge rgb(170 50 220 / 0.6);
border-radius: 2rem;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="transition-all" id="example-element">
    This is a box with an outline around it.
  </div>
</section>
```

```css interactive-example
#example-element {
  padding: 0.75rem;
  width: 80%;
  height: 100px;
}
```

## Constituent properties

This property is a shorthand for the following CSS properties:

- [outline-width](https://developer.mozilla.org/en-US/docs/Web/CSS/outline-width)
- [outline-style](Web-CSS-Reference-Properties-outline-style--90654d8de8.md)
- [outline-color](Web-CSS-Reference-Properties-outline-color--133091f0ae.md)

## Syntax

```css
/* style */
outline: solid;

/* style | color */
outline: dashed #ff6666;

/* width | style */
outline: thick inset;

/* width | style | color*/
outline: 3px solid green;

/* Global values */
outline: inherit;
outline: initial;
outline: revert;
outline: revert-layer;
outline: unset;
```

### Values

This property is specified as one, two, or three values from the following list:

- `<'outline-width'>`
  - : A [line-width](Web-CSS-Reference-Values-line-width--a2541619d9.md) value setting the thickness of the outline. Defaults to `medium` if absent. See [outline-width](https://developer.mozilla.org/en-US/docs/Web/CSS/outline-width).
- `<'outline-style'>`
  - : Sets the style of the outline. Defaults to `none` if absent. See [outline-style](Web-CSS-Reference-Properties-outline-style--90654d8de8.md).
- `<'outline-color'>`
  - : Sets the color of the outline. Defaults to `invert` for browsers supporting it, `currentColor` for the others. See [outline-color](Web-CSS-Reference-Properties-outline-color--133091f0ae.md).

## Description

The `outline` shorthand property sets the style, color, and width of an element's outline. It can be specified using one, two, or three values. The order of the values does not matter. Any omitted sub-values are set to their [initial value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md).

The outline will be invisible for many elements if its style is not defined. This is because the style defaults to `none`. A notable exception is `input` elements, which are given default styling by browsers.

Outline is a line outside of the element's [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md). Unlike other areas of the box, outlines don't take up space, so they don't affect the layout of the document in any way.

There are a few properties that affect an outline's appearance. It is possible to change the style, color, and width using the `outline` property, the distance from the border using the [outline-offset](https://developer.mozilla.org/en-US/docs/Web/CSS/outline-offset) property, and corner angles using the [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) property.

An outline is not required to be rectangular: While dealing with multiline text, some browsers will draw an outline for each line box separately, while others will wrap the whole text with a single outline.

## Accessibility

Assigning `outline` a value of `0` or `none` will remove the browser's default focus style. If an element can be interacted with it must have a visible focus indicator. Provide obvious focus styling if the default focus style is removed.

- [How to Design Useful and Usable Focus Indicators](https://www.deque.com/blog/give-site-focus-tips-designing-usable-focus-indicators/)
- WCAG 2.1: [Understanding Success Criterion 2.4.7: Focus Visible](https://www.w3.org/WAI/WCAG21/Understanding/focus-visible.html)

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/outline)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/outline)

## Examples

### Using outline to set a focus style

#### HTML

```html
<a href="#">This link has a special focus style.</a>
```

#### CSS

```css
a {
  border: 1px solid;
  border-radius: 3px;
  display: inline-block;
  margin: 10px;
  padding: 5px;
}

a:focus {
  outline: 4px dotted #ee7733;
  outline-offset: 4px;
  background: #ffffaa;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/outline)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/outline)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/outline)

## See also

- [outline-width](https://developer.mozilla.org/en-US/docs/Web/CSS/outline-width)
- [outline-style](Web-CSS-Reference-Properties-outline-style--90654d8de8.md)
- [outline-color](Web-CSS-Reference-Properties-outline-color--133091f0ae.md)
- [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md)
