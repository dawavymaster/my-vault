---
title: MDN — `border-color` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-color
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5ca5eb1ef205dfb987d623817e987c135644643c88e82dd3e8738e159d235a1f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 229
---

# MDN — `border-color` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [Applying color to HTML elements using CSS](Web-CSS-Guides-Colors-Applying_color--16154875a8.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`border` CSS property](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) · [`border-style` CSS property](Web-CSS-Reference-Properties-border-style--d125c3721e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-color) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/border-color/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/border-color/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.border-color`

## Reference text

The **`border-color`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property sets the color of an element's border.

[MDN InteractiveExample — CSS Demo: border-color](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-color)

```css interactive-example-choice
border-color: red;
```

```css interactive-example-choice
border-color: red #32a1ce;
```

```css interactive-example-choice
border-color: red rgb(170 50 220 / 0.6) green;
```

```css interactive-example-choice
border-color: red yellow green hsl(60 90% 50% / 0.8);
```

```css interactive-example-choice
border-color: red yellow green transparent;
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
  color: black;
  border: 0.75em solid;
  padding: 0.75em;
  width: 80%;
  height: 100px;
}
```

## Constituent properties

This property is a shorthand for the following CSS properties:

- [border-bottom-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-color)
- [border-left-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-left-color)
- [border-right-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-color)
- [border-top-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-color)

## Syntax

```css
/* <color> values */
border-color: red;

/* top and bottom | left and right */
border-color: red #f015ca;

/* top | left and right | bottom */
border-color: red rgb(240 30 50 / 70%) green;

/* top | right | bottom | left */
border-color: red yellow green blue;

/* Global values */
border-color: inherit;
border-color: initial;
border-color: revert;
border-color: revert-layer;
border-color: unset;
```

The `border-color` property may be specified using one, two, three, or four values.

- When **one** value is specified, it applies the same color to **all four sides**.
- When **two** values are specified, the first color applies to the **top and bottom**, the second to the **left and right**.
- When **three** values are specified, the first color applies to the **top**, the second to the **left and right**, the third to the **bottom**.
- When **four** values are specified, the colors apply to the **top**, **right**, **bottom**, and **left** in that order (clockwise).

### Values

- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
  - : Defines the color of the border.

## Description

Each side can be set individually using [border-top-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-color), [border-right-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-color), [border-bottom-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-color), and [border-left-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-left-color); or using the writing mode-aware [border-block-start-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-color), [border-block-end-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-end-color), [border-inline-start-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-start-color), and [border-inline-end-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-end-color).

You can find out more information about border colors in [Applying colors to HTML elements](Web-CSS-Guides-Colors-Applying_color--16154875a8.md).

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-color)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-color)

## Examples

### Complete border-color usage

#### HTML

```html
<div id="justone">
  <p><code>border-color: red;</code> is equivalent to</p>
  <ul>
    <li><code>border-top-color: red;</code></li>
    <li><code>border-right-color: red;</code></li>
    <li><code>border-bottom-color: red;</code></li>
    <li><code>border-left-color: red;</code></li>
  </ul>
</div>
<div id="horzvert">
  <p><code>border-color: gold red;</code> is equivalent to</p>
  <ul>
    <li><code>border-top-color: gold;</code></li>
    <li><code>border-right-color: red;</code></li>
    <li><code>border-bottom-color: gold;</code></li>
    <li><code>border-left-color: red;</code></li>
  </ul>
</div>
<div id="topvertbott">
  <p><code>border-color: red cyan gold;</code> is equivalent to</p>
  <ul>
    <li><code>border-top-color: red;</code></li>
    <li><code>border-right-color: cyan;</code></li>
    <li><code>border-bottom-color: gold;</code></li>
    <li><code>border-left-color: cyan;</code></li>
  </ul>
</div>
<div id="trbl">
  <p><code>border-color: red cyan black gold;</code> is equivalent to</p>
  <ul>
    <li><code>border-top-color: red;</code></li>
    <li><code>border-right-color: cyan;</code></li>
    <li><code>border-bottom-color: black;</code></li>
    <li><code>border-left-color: gold;</code></li>
  </ul>
</div>
```

#### CSS

```css
#justone {
  border-color: red;
}

#horzvert {
  border-color: gold red;
}

#topvertbott {
  border-color: red cyan gold;
}

#trbl {
  border-color: red cyan black gold;
}

/* Set width and style for all divs */
div {
  border: solid 0.3em;
  width: auto;
  margin: 0.5em;
  padding: 0.5em;
}

ul {
  margin: 0;
  list-style: none;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-color)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-color)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-color)

## See also

- Border-color related CSS properties: [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md), [border-top-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-color), [border-right-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-color), [border-bottom-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-color), [border-left-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-left-color),
- Other border-related CSS properties: [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md), [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md)
- The [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) data type
- Other color-related properties: [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color), [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md), [outline-color](Web-CSS-Reference-Properties-outline-color--133091f0ae.md), [text-decoration-color](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md), [text-emphasis-color](https://developer.mozilla.org/en-US/docs/Web/CSS/text-emphasis-color), [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md), [caret-color](Web-CSS-Reference-Properties-caret-color--ec352452fe.md), and [column-rule-color](Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md)
- [Applying color to HTML elements using CSS](Web-CSS-Guides-Colors-Applying_color--16154875a8.md)
