---
title: MDN — `text-decoration-color` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-color
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 20e5ad8d7a0f6cb0bf031552537c2afd563b32e46ef4dda1d0dccd27812a07ef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 275
---

# MDN — `text-decoration-color` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Perceivable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`border-color` CSS property](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md) · [`caret-color` CSS property](Web-CSS-Reference-Properties-caret-color--ec352452fe.md) · [`column-rule-color` CSS property](Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-color) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-decoration-color/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-decoration-color/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.text-decoration-color`

## Reference text

The **`text-decoration-color`** [CSS](Web-CSS--2f6ea8623d.md) property sets the color of decorations added to text by [text-decoration-line](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md).

The color applies to decorations, such as underlines, overlines, strikethroughs, and wavy lines like those used to mark misspellings, in the scope of the property's value.

CSS does not provide a direct mechanism for specifying a unique color for each line type. This effect can nevertheless be achieved by nesting elements, applying a different line type to each element (with the [text-decoration-line](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md) property), and specifying the line color (with `text-decoration-color`) on a per-element basis.

[MDN InteractiveExample — CSS Demo: text-decoration-color](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-color)

```css interactive-example-choice
text-decoration-color: red;
```

```css interactive-example-choice
text-decoration-color: #21ff21;
```

```css interactive-example-choice
text-decoration-color: rgb(255 90 255);
```

```css interactive-example-choice
text-decoration-color: hsl(70 100% 40%);
```

```css interactive-example-choice
text-decoration-color: currentColor;
```

```html interactive-example
<section id="default-example">
  <p>
    I'd far rather be
    <span class="transition-all" id="example-element">happy than right</span>
    any day.
  </p>
</section>
```

```css interactive-example
p {
  font: 1.5em sans-serif;
}

#example-element {
  text-decoration-line: underline;
}
```

## Syntax

```css
/* <color> values */
text-decoration-color: currentColor;
text-decoration-color: red;
text-decoration-color: #00ff00;
text-decoration-color: rgb(255 128 128 / 50%);
text-decoration-color: transparent;

/* Global values */
text-decoration-color: inherit;
text-decoration-color: initial;
text-decoration-color: revert;
text-decoration-color: revert-layer;
text-decoration-color: unset;
```

### Values

This property is specified as one `<color>` value:

- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
  - : The color of the line decoration.

## Accessibility

It is important to ensure that the contrast ratio between the color of the text, the background the text is placed over, and the text decoration line is high enough that people experiencing low vision conditions will be able to read the content of the page. Color contrast ratio is determined by comparing the luminosity of the text and background color values.

Color alone should not be used to convey meaning. For example, change of text and text-decoration-color alone is not enough to indicate a link has focus.

- [WebAIM: Color Contrast Checker](https://webaim.org/resources/contrastchecker/)
- [MDN Understanding WCAG, Guideline 1.4 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md)
- [Understanding Success Criterion 1.4.3 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/visual-audio-contrast-contrast.html)

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-color)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-color)

## Examples

### Basic example

```html
<p>
  This paragraph has <s>some erroneous text</s> inside it that I want to call
  attention to.
</p>
```

```css
p {
  text-decoration-line: underline;
  text-decoration-color: cyan;
}

s {
  text-decoration-line: line-through;
  text-decoration-color: red;
  text-decoration-style: wavy;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-color)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-color)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-decoration-color)

## See also

- When setting multiple line-decoration properties at once, it may be more convenient to use the [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) shorthand property instead.
- The [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) data type
- Other color-related properties: [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md), [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md), [outline-color](Web-CSS-Reference-Properties-outline-color--133091f0ae.md), [text-emphasis-color](https://developer.mozilla.org/en-US/docs/Web/CSS/text-emphasis-color), [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md), [caret-color](Web-CSS-Reference-Properties-caret-color--ec352452fe.md), and [column-rule-color](Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md)
