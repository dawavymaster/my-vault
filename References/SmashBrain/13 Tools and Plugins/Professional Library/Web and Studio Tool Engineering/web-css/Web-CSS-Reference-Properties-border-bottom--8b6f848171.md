---
title: MDN — `border-bottom` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-bottom
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 256669012ad14613d026e1c2a31c8512ac55784b6cb2dd7fda753a6c2abe18ad
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 175
---

# MDN — `border-bottom` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [`border` CSS property](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) · [`border-block` CSS property](Web-CSS-Reference-Properties-border-block--ef07351146.md) · [`outline` CSS property](Web-CSS-Reference-Properties-outline--293c0829fe.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-bottom) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/border-bottom/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/border-bottom/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.border-bottom`

## Reference text

The **`border-bottom`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property sets an element's bottom [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md). It sets the values of [border-bottom-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-width), [border-bottom-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-style) and [border-bottom-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-color).

[MDN InteractiveExample — CSS Demo: border-bottom](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-bottom)

```css interactive-example-choice
border-bottom: solid;
```

```css interactive-example-choice
border-bottom: dashed red;
```

```css interactive-example-choice
border-bottom: 1rem solid;
```

```css interactive-example-choice
border-bottom: thick double #32a1ce;
```

```css interactive-example-choice
border-bottom: 4mm ridge rgb(211 220 50 / 0.6);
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

- [border-bottom-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-color)
- [border-bottom-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-style)
- [border-bottom-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-width)

## Syntax

```css
border-bottom: 1px;
border-bottom: 2px dotted;
border-bottom: medium dashed blue;

/* Global values */
border-bottom: inherit;
border-bottom: initial;
border-bottom: revert;
border-bottom: revert-layer;
border-bottom: unset;
```

The three values of the shorthand property can be specified in any order, and one or two of them may be omitted.

### Values

- `<br-width>`
  - : See [border-bottom-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-width).
- `<br-style>`
  - : See [border-bottom-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-style).
- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
  - : See [border-bottom-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-color).

## Description

As with all shorthand properties, `border-bottom` always sets the values of all of the properties that it can set, even if they are not specified. It sets those that are not specified to their default values. Consider the following code:

```css
border-bottom-style: dotted;
border-bottom: thick green;
```

It is actually the same as this one:

```css
border-bottom-style: dotted;
border-bottom: none thick green;
```

The value of [border-bottom-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-style) given before `border-bottom` is ignored. Since the default value of [border-bottom-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-style) is `none`, not specifying the `border-style` part results in no border.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-bottom)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-bottom)

## Examples

### Applying a bottom border

#### HTML

```html
<div>This box has a border on the bottom side.</div>
```

#### CSS

```css
div {
  border-bottom: 4px dashed blue;
  background-color: gold;
  height: 100px;
  width: 100px;
  font-weight: bold;
  text-align: center;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-bottom)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-bottom)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-bottom)

## See also

- [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md)
- [border-block](Web-CSS-Reference-Properties-border-block--ef07351146.md)
- [outline](Web-CSS-Reference-Properties-outline--293c0829fe.md)
