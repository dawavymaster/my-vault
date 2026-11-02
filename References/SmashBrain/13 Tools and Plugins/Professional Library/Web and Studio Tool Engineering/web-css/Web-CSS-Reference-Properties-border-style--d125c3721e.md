---
title: MDN — `border-style` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-style
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 043866f55b0fb267cf793254bb406fa5542e1dd87d26f82a41e2d53089d13287
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 506
---

# MDN — `border-style` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [`background-image` CSS property](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) · [`border` CSS property](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) · [`border-color` CSS property](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-style) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/border-style/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/border-style/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.border-style`

## Reference text

The **`border-style`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property sets the line style for all four sides of an element's border.

[MDN InteractiveExample — CSS Demo: border-style](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-style)

```css interactive-example-choice
border-style: none;
```

```css interactive-example-choice
border-style: dotted;
```

```css interactive-example-choice
border-style: inset;
```

```css interactive-example-choice
border-style: dashed solid;
```

```css interactive-example-choice
border-style: dashed double none;
```

```css interactive-example-choice
border-style: dashed groove none dotted;
```

```html interactive-example
<section id="default-example">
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

body {
  background-color: white;
}
```

## Constituent properties

This property is a shorthand for the following CSS properties:

- [border-bottom-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-style)
- [border-left-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-left-style)
- [border-right-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-style)
- [border-top-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-style)

## Syntax

```css
/* Keyword values */
border-style: none;
border-style: hidden;
border-style: dotted;
border-style: dashed;
border-style: solid;
border-style: double;
border-style: groove;
border-style: ridge;
border-style: inset;
border-style: outset;

/* top and bottom | left and right */
border-style: dotted solid;

/* top | left and right | bottom */
border-style: hidden double dashed;

/* top | right | bottom | left */
border-style: none solid dotted dashed;

/* Global values */
border-style: inherit;
border-style: initial;
border-style: revert;
border-style: revert-layer;
border-style: unset;
```

The `border-style` property may be specified using one, two, three, or four values.

- When **one** value is specified, it applies the same style to **all four sides**.
- When **two** values are specified, the first style applies to the **top and bottom**, the second to the **left and right**.
- When **three** values are specified, the first style applies to the **top**, the second to the **left and right**, the third to the **bottom**.
- When **four** values are specified, the styles apply to the **top**, **right**, **bottom**, and **left** in that order (clockwise).

Each value is a keyword chosen from the list below.

### Values

- `<line-style>`
  - : Describes the style of the border. It can have the following values:
    - `none`
      - : Like the `hidden` keyword, displays no border. Unless a [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) is set, the [used value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) of the same side's [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md) will be `0`, even if the specified value is something else. In the case of table cell and border collapsing, the `none` value has the _lowest_ priority: if any other conflicting border is set, it will be displayed.
    - `hidden`
      - : Like the `none` keyword, displays no border. Unless a [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) is set, the [used value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) of the same side's [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md) will be `0`, even if the specified value is something else. In the case of table cell and border collapsing, the `hidden` value has the _highest_ priority: if any other conflicting border is set, it won't be displayed.
    - `dotted`
      - : Displays a series of rounded dots. The spacing of the dots is not defined by the specification and is implementation-specific. The radius of the dots is half the computed value of the same side's [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md).
    - `dashed`
      - : Displays a series of short square-ended dashes or line segments. The exact size and length of the segments are not defined by the specification and are implementation-specific.
    - `solid`
      - : Displays a single, straight, solid line.
    - `double`
      - : Displays two straight lines that add up to the pixel size defined by [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md).
    - `groove`
      - : Displays a border with a carved appearance. It is the opposite of `ridge`.
    - `ridge`
      - : Displays a border with an extruded appearance. It is the opposite of `groove`.
    - `inset`
      - : Displays a border that makes the element appear embedded. It is the opposite of `outset`. When applied to a table cell with [border-collapse](https://developer.mozilla.org/en-US/docs/Web/CSS/border-collapse) set to `collapsed`, this value behaves like `ridge`.
    - `outset`
      - : Displays a border that makes the element appear embossed. It is the opposite of `inset`. When applied to a table cell with [border-collapse](https://developer.mozilla.org/en-US/docs/Web/CSS/border-collapse) set to `collapsed`, this value behaves like `groove`.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-style)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-style)

## Examples

### All property values

Here is an example of all the property values.

#### HTML

```html
<pre class="b1">none</pre>
<pre class="b2">hidden</pre>
<pre class="b3">dotted</pre>
<pre class="b4">dashed</pre>
<pre class="b5">solid</pre>
<pre class="b6">double</pre>
<pre class="b7">groove</pre>
<pre class="b8">ridge</pre>
<pre class="b9">inset</pre>
<pre class="b10">outset</pre>
```

#### CSS

```css
pre {
  height: 80px;
  width: 120px;
  margin: 20px;
  padding: 20px;
  display: inline-block;
  background-color: palegreen;
  border-width: 5px;
  box-sizing: border-box;
}

/* border-style example classes */
.b1 {
  border-style: none;
}

.b2 {
  border-style: hidden;
}

.b3 {
  border-style: dotted;
}

.b4 {
  border-style: dashed;
}

.b5 {
  border-style: solid;
}

.b6 {
  border-style: double;
}

.b7 {
  border-style: groove;
}

.b8 {
  border-style: ridge;
}

.b9 {
  border-style: inset;
}

.b10 {
  border-style: outset;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-style)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-style)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-style)

## See also

- The border-related shorthand CSS properties: [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md), [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md), [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md), [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md)
