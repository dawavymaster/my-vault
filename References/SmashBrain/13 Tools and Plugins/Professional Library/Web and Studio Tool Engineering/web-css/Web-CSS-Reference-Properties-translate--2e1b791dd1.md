---
title: MDN — `translate` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/translate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9a2522b310443d1c441b9efc4b8753e428bd0fde1c3be22dc562299d745eef74
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 230
---

# MDN — `translate` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`transform` CSS property](Web-CSS-Reference-Properties-transform--5b65cb0acf.md) · [`<length>` CSS type](Web-CSS-Reference-Values-length--3aea6e399e.md) · [`<percentage>` CSS type](Web-CSS-Reference-Values-percentage--0da59b43b6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/translate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/translate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/translate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.translate`

## Reference text

The **`translate`** [CSS](Web-CSS--2f6ea8623d.md) property allows you to specify translation transforms individually and independently of the [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property. This maps better to typical user interface usage, and saves having to remember the exact order of transform functions to specify in the `transform` value.

[MDN InteractiveExample — CSS Demo: translate](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/translate)

```css interactive-example-choice
translate: none;
```

```css interactive-example-choice
translate: 40px;
```

```css interactive-example-choice
translate: 50% -40%;
```

```css interactive-example-choice
translate: 20px 4rem;
```

```css interactive-example-choice
translate: 20px 4rem 150px;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="transition-all" id="example-element">
    <div class="face front">1</div>
    <div class="face back">2</div>
    <div class="face right">3</div>
    <div class="face left">4</div>
    <div class="face top">5</div>
    <div class="face bottom">6</div>
  </div>
</section>
```

```css interactive-example
#default-example {
  background: linear-gradient(skyblue, khaki);
  perspective: 800px;
  perspective-origin: 150% 150%;
}

#example-element {
  width: 100px;
  height: 100px;
  perspective: 550px;
  transform-style: preserve-3d;
}

.face {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  height: 100%;
  position: absolute;
  backface-visibility: inherit;
  font-size: 60px;
  color: white;
}

.front {
  background: rgb(90 90 90 / 0.7);
  transform: translateZ(50px);
}

.back {
  background: rgb(0 210 0 / 0.7);
  transform: rotateY(180deg) translateZ(50px);
}

.right {
  background: rgb(210 0 0 / 0.7);
  transform: rotateY(90deg) translateZ(50px);
}

.left {
  background: rgb(0 0 210 / 0.7);
  transform: rotateY(-90deg) translateZ(50px);
}

.top {
  background: rgb(210 210 0 / 0.7);
  transform: rotateX(90deg) translateZ(50px);
}

.bottom {
  background: rgb(210 0 210 / 0.7);
  transform: rotateX(-90deg) translateZ(50px);
}
```

## Syntax

```css
/* Keyword value */
translate: none;

/* Single values */
translate: 100px;
translate: 50%;

/* Two values */
translate: 100px 200px;
translate: 50% 105px;

/* Three values */
translate: 50% 105px 5rem;

/* Global values */
translate: inherit;
translate: initial;
translate: revert;
translate: revert-layer;
translate: unset;
```

### Values

- Single [&lt;length-percentage&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) value
  - : A [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) that specifies a translation along the X-axis. Equivalent to a `translate()` (2D translation) function with a single value specified.
- Two [&lt;length-percentage&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) values
  - : Two [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) that specify the X and Y axis translation values (respectively) of a 2D translation. Equivalent to a `translate()` (2D translation) function with two values specified.
- Three values
  - : Two [&lt;length-percentage&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) and single [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) values that specify the X, Y, and Z axis translation values (respectively) of a 3D translation. Equivalent to a `translate3d()` (3D translation) function.
- `none`
  - : Specifies that no translation should be applied.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/translate)

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/translate)

## Examples

### Translating an element on hover

This example shows how to use the `translate` property to move an element in three axes.
The first box is moved along the X axis and the second box is moved along the X and Y axes.
The third box is moved along the X, Y and Z axes and has the appearance of moving toward the viewer because of the addition of [perspective](https://developer.mozilla.org/en-US/docs/Web/CSS/perspective) to the parent element.

#### HTML

```html
<div class="wrapper">
  <div id="box1">translate X</div>
  <div id="box2">translate X,Y</div>
  <div id="box3">translate X,Y,Z</div>
</div>
```

#### CSS

```css
.wrapper {
  perspective: 100px;
  display: inline-flex;
  gap: 1em;
}
.wrapper > div {
  width: 7em;
  line-height: 7em;
  text-align: center;
  transition: 0.5s ease-in-out;
  border: 3px dotted;
}
#box1:hover {
  translate: 20px;
}

#box2:hover {
  translate: 20px 20px;
}

#box3:hover {
  translate: 5px 5px 30px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/translate)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/translate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/translate)

## See also

- [scale](https://developer.mozilla.org/en-US/docs/Web/CSS/scale)
- [rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/rotate)
- [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md)

Note: skew is not an independent transform value
