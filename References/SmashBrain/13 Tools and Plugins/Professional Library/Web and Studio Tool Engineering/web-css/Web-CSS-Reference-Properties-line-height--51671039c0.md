---
title: MDN — `line-height` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-height
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9ec397facc0a3f60516ced795722abbaecfa9ee42e7e900d369f89ece8bacd4c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 423
---

# MDN — `line-height` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Leading](../glossary/Glossary-Leading--fbc83fecc3.md) · [Replaced elements](../glossary/Glossary-Replaced_elements--12ddf41444.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`font` CSS property](Web-CSS-Reference-Properties-font--e07e78ca0d.md) · [`font-size` CSS property](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) · [`writing-mode` CSS property](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-height) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/line-height/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/line-height/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.line-height`

## Reference text

The **`line-height`** [CSS](Web-CSS--2f6ea8623d.md) property sets the height of a line box in horizontal [writing modes](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md). In vertical writing modes, it sets the width of a line box. It's commonly used to set the distance between lines of text. On block-level elements in horizontal writing modes, it specifies the preferred height of line boxes within the element, and on non-[replaced](../glossary/Glossary-Replaced_elements--12ddf41444.md) inline elements, it specifies the height that is used to calculate line box height.

[MDN InteractiveExample — CSS Demo: line-height](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-height)

```css interactive-example-choice
line-height: normal;
```

```css interactive-example-choice
line-height: 2.5;
```

```css interactive-example-choice
line-height: 3em;
```

```css interactive-example-choice
line-height: 150%;
```

```css interactive-example-choice
line-height: 32px;
```

```html interactive-example
<section id="default-example">
  <div class="transition-all" id="example-element">
    Far out in the uncharted backwaters of the unfashionable end of the western
    spiral arm of the Galaxy lies a small unregarded yellow sun.
  </div>
</section>
```

```css interactive-example
#example-element {
  font-family: "Georgia", serif;
  max-width: 200px;
}
```

## Syntax

```css
/* Keyword value */
line-height: normal;

/* Unitless values: use this number multiplied
by the element's font size */
line-height: 3.5;

/* <length> values */
line-height: 3em;

/* <percentage> values */
line-height: 34%;

/* Global values */
line-height: inherit;
line-height: initial;
line-height: revert;
line-height: revert-layer;
line-height: unset;
```

### Values

This property is specified as a single value from the following list:

- `normal`
  - : Depends on the user agent. Desktop browsers (including Firefox) use a default value of roughly **`1.2`**, depending on the element's `font-family`.
- `<number>` (unitless)
  - : The used value is this unitless [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) multiplied by the element's own font size. The computed value is the same as the specified `<number>`. In most cases, **this is the preferred way** to set `line-height` and avoid unexpected results due to inheritance.
- `<length>`
  - : The specified [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) is used in the calculation of the line box height. Values given in **em** units may produce unexpected results (see example below).
- `<percentage>`
  - : Relative to the font size of the element itself. The computed value is this [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) multiplied by the element's computed font size. **Percentage** values may produce unexpected results (see the second example below).

## Accessibility

Use a minimum value of `1.5` for `line-height` for main paragraph content. This will help people experiencing low vision conditions, as well as people with cognitive concerns such as Dyslexia. If the page is zoomed to increase the text size, using a unitless value ensures that the line height will scale proportionately.

[W3C Understanding WCAG 2.2](https://w3c.github.io/wcag/guidelines/22/#visual-presentation)

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-height)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-height)

## Examples

### Basic example

```css
/* All rules below have the same resultant line height */

/* number/unitless */
div {
  line-height: 1.2;
  font-size: 10pt;
}

/* length */
div {
  line-height: 1.2em;
  font-size: 10pt;
}

/* percentage */
div {
  line-height: 120%;
  font-size: 10pt;
}

/* font shorthand */
div {
  font:
    10pt/1.2 "Bitstream Charter",
    "Georgia",
    serif;
}
```

It is often more convenient to set `line-height` by using the [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md) shorthand as shown above, but this requires the `font-family` property to be specified as well.

### Prefer unitless numbers for line-height values

This example shows why it is better to use [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) values instead of [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) values. We will use two [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements. The first div, with the green border, uses a unitless `line-height` value. The second div, with the red border, uses a `line-height` value defined in `em`s.

#### HTML

```html
<div class="box green">
  <h1>Avoid unexpected results by using unitless line-height.</h1>
  Length and percentage line-heights have poor inheritance behavior.
</div>

<div class="box red">
  <h1>Avoid unexpected results by using unitless line-height.</h1>
  Length and percentage line-heights have poor inheritance behavior
</div>

<!-- The first <h1> line-height is calculated from its own font-size   (30px × 1.1) = 33px -->
<!-- The second <h1> line-height results from the red div's font-size  (15px × 1.1) = 16.5px, probably not what you want -->
```

#### CSS

```css
.green {
  line-height: 1.1;
  border: solid limegreen;
}

.red {
  line-height: 1.1em;
  border: solid red;
}

h1 {
  font-size: 30px;
}

.box {
  width: 18em;
  display: inline-block;
  vertical-align: top;
  font-size: 15px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-height)

### Space between lines in vertical writing modes

The `line-height` property can be used to adjust space between vertical lines in vertical writing modes.

```html hidden
<div class="haiku">
  古池や蛙飛び込む水の音<br />
  ふるいけやかわずとびこむみずのおと<br />
  富士の風や扇にのせて江戸土産<br />
  ふじのかぜやおうぎにのせてえどみやげ<br />
</div>

<div class="haiku wide">
  古池や蛙飛び込む水の音<br />
  ふるいけやかわずとびこむみずのおと<br />
  富士の風や扇にのせて江戸土産<br />
  ふじのかぜやおうぎにのせてえどみやげ<br />
</div>
```

```css
.haiku {
  border: 1px solid;
  margin-bottom: 1rem;
  padding: 0.5rem;
  background-color: wheat;

  writing-mode: vertical-rl;
}

.wide {
  line-height: 2;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-height)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-height)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-height)

## See also

- [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md), [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md)
- [Leading](../glossary/Glossary-Leading--fbc83fecc3.md)
