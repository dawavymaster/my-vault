---
title: MDN — `outline-color` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/outline-color
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 54c3fc84147b88c9429ed09aed589de1444d4c3edbb618596952802832716d46
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 373
---

# MDN — `outline-color` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Perceivable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`accent-color` CSS property](Web-CSS-Reference-Properties-accent-color--ff9fe4f908.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`border` CSS property](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) · [`border-color` CSS property](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/outline-color) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/outline-color/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/outline-color/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.outline-color`

## Reference text

The **`outline-color`** [CSS](Web-CSS--2f6ea8623d.md) property sets the color of an element's outline.

[MDN InteractiveExample — CSS Demo: outline-color](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/outline-color)

```css interactive-example-choice
outline-color: red;
```

```css interactive-example-choice
outline-color: #32a1ce;
```

```css interactive-example-choice
outline-color: rgb(170 50 220 / 0.6);
```

```css interactive-example-choice
outline-color: hsl(60 90% 50% / 0.8);
```

```css interactive-example-choice
outline-color: currentColor;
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
  outline: 0.75em solid;
  padding: 0.75em;
  width: 80%;
  height: 100px;
}
```

## Syntax

```css
/* <color> values */
outline-color: #f92525;
outline-color: rgb(30 222 121);
outline-color: blue;

/* Global values */
outline-color: inherit;
outline-color: initial;
outline-color: revert;
outline-color: revert-layer;
outline-color: unset;
```

The `outline-color` property is specified as any one of the values listed below.

### Values

- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
  - : The color of the outline, specified as a `<color>`.

The specification also lists an additional value, `auto`, which is not currently supported in any browsers. When implemented, `auto` will compute to [`currentColor`](Web-CSS-Reference-Values-color_value--d48afe8bad.md) unless [outline-style](Web-CSS-Reference-Properties-outline-style--90654d8de8.md) is set to `auto` then it will compute to the [accent color](Web-CSS-Reference-Properties-accent-color--ff9fe4f908.md).

## Description

An outline is a line that is drawn around an element, outside the [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md). Unlike the element's border, the outline is drawn outside the element's frame, and may overlap other content. The border, on the other hand, will actually alter the page's layout to ensure that it fits without overlapping anything else (unless you explicitly set it to overlap).

It is often more convenient to use the shorthand property [outline](Web-CSS-Reference-Properties-outline--293c0829fe.md) when defining the appearance of an outline.

## Accessibility

Custom [focus styles](Web-CSS-Reference-Selectors--focus--326e3930ee.md) commonly involve making adjustments to the [outline](Web-CSS-Reference-Properties-outline--293c0829fe.md) property. If the color of the outline is adjusted, it is important to ensure that the contrast ratio between it and the background the outline is placed over is high enough that people experiencing low vision conditions will be able to perceive it.

An outline is a visual indicator. In order to meet current [Web Content Accessibility Guidelines (WCAG)](https://www.w3.org/WAI/standards-guidelines/wcag/), [Success Criterion 1.4.11 Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast) requires a contrast ratio of at least 3:1 between the outline and the adjacent colors it sits against. Note that when the outline is used as a focus indicator, the adjacent colors include both the background outside the element and the element's own background when the outline borders both.

- [WebAIM: Color Contrast Checker](https://webaim.org/resources/contrastchecker/)
- [MDN Understanding WCAG, Guideline 1.4 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md)
- [Understanding Success Criterion 1.4.11: Non-text Contrast | W3C Understanding WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast)

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/outline-color)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/outline-color)

## Examples

### Setting a solid blue outline

#### HTML

```html
<p>My outline is blue, as you can see.</p>
```

#### CSS

```css
p {
  outline: 2px solid; /* Set the outline width and style */
  outline-color: blue; /* Set the outline color */
  margin: 5px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/outline-color)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/outline-color)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/outline-color)

## See also

- [outline](Web-CSS-Reference-Properties-outline--293c0829fe.md)
- [outline-width](https://developer.mozilla.org/en-US/docs/Web/CSS/outline-width)
- [outline-style](Web-CSS-Reference-Properties-outline-style--90654d8de8.md)
- The [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) data type
- Other color-related properties: [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color), [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md), [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md), [text-decoration-color](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md), [text-emphasis-color](https://developer.mozilla.org/en-US/docs/Web/CSS/text-emphasis-color), [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md), [caret-color](Web-CSS-Reference-Properties-caret-color--ec352452fe.md), and [column-rule-color](Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md)
