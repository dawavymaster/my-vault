---
title: MDN — `border-right` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-right
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ce0d79c4f4b2407db365f9b49a46b128782fdcf3e2b3850fc5aed0c05472c585
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 173
---

# MDN — `border-right` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [`border` CSS property](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) · [`border-block` CSS property](Web-CSS-Reference-Properties-border-block--ef07351146.md) · [`outline` CSS property](Web-CSS-Reference-Properties-outline--293c0829fe.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-right) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/border-right/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/border-right/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.border-right`

## Reference text

The **`border-right`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property sets all the properties of an element's right [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md).

[MDN InteractiveExample — CSS Demo: border-right](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-right)

```css interactive-example-choice
border-right: solid;
```

```css interactive-example-choice
border-right: dashed red;
```

```css interactive-example-choice
border-right: 1rem solid;
```

```css interactive-example-choice
border-right: thick double #32a1ce;
```

```css interactive-example-choice
border-right: 4mm ridge rgb(211 220 50 / 0.6);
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

- [border-right-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-color)
- [border-right-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-style)
- [border-right-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-width)

## Syntax

```css
border-right: 1px;
border-right: 2px dotted;
border-right: medium dashed green;

/* Global values */
border-right: inherit;
border-right: initial;
border-right: revert;
border-right: revert-layer;
border-right: unset;
```

The three values of the shorthand property can be specified in any order, and one or two of them may be omitted.

### Values

- `<br-width>`
  - : See [border-right-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-width).
- `<br-style>`
  - : See [border-right-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-style).
- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
  - : See [border-right-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-color).

## Description

As with all shorthand properties, `border-right` always sets the values of all of the properties that it can set, even if they are not specified. It sets those that are not specified to their default values. Consider the following code:

```css
border-right-style: dotted;
border-right: thick green;
```

It is actually the same as this one:

```css
border-right-style: dotted;
border-right: none thick green;
```

The value of [border-right-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-style) given before `border-right` is ignored. Since the default value of [border-right-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-style) is `none`, not specifying the `border-style` part results in no border.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-right)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-right)

## Examples

### Applying a right border

#### HTML

```html
<div>This box has a border on the right side.</div>
```

#### CSS

```css
div {
  border-right: 4px dashed blue;
  background-color: gold;
  height: 100px;
  width: 100px;
  font-weight: bold;
  text-align: center;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-right)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-right)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-right)

## See also

- [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md)
- [border-block](Web-CSS-Reference-Properties-border-block--ef07351146.md)
- [outline](Web-CSS-Reference-Properties-outline--293c0829fe.md)
