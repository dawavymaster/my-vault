---
title: MDN — `perspective-origin` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/perspective-origin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0fe55666a75a3430efdd15f6577b1263cd6137b3e57867dc5fc447582b9e48c8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 285
---

# MDN — `perspective-origin` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS transforms](Web-CSS-Guides-Transforms-Using--ad5981b56f.md) · [`transform-style` CSS property](Web-CSS-Reference-Properties-transform-style--5cd95aa351.md) · [`<transform-function>` CSS type](Web-CSS-Reference-Values-transform-function--b633cc70ef.md) · [`perspective()` CSS function](Web-CSS-Reference-Values-transform-function-perspective--ade523d515.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/perspective-origin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/perspective-origin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/perspective-origin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.perspective-origin`

## Reference text

The **`perspective-origin`** [CSS](Web-CSS--2f6ea8623d.md) property determines the position at which the viewer is looking. It is used as the _vanishing point_ by the [perspective](https://developer.mozilla.org/en-US/docs/Web/CSS/perspective) property.

The **`perspective-origin`** and [perspective](https://developer.mozilla.org/en-US/docs/Web/CSS/perspective) properties are attached to the parent of a child transformed in 3-dimensional space, unlike the [`perspective()`](Web-CSS-Reference-Values-transform-function-perspective--ade523d515.md) transform function which is placed on the element being transformed.

[MDN InteractiveExample — CSS Demo: perspective-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/perspective-origin)

```css interactive-example-choice
perspective-origin: center;
```

```css interactive-example-choice
perspective-origin: top;
```

```css interactive-example-choice
perspective-origin: bottom right;
```

```css interactive-example-choice
perspective-origin: -170%;
```

```css interactive-example-choice
perspective-origin: 500% 200%;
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
  perspective: 550px;
}

#example-element {
  width: 100px;
  height: 100px;
  transform-style: preserve-3d;
  perspective: 250px;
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
/* One-value syntax */
perspective-origin: x-position;

/* Two-value syntax */
perspective-origin: x-position y-position;

/* When both x-position and y-position are keywords,
   the following is also valid */
perspective-origin: y-position x-position;

/* Global values */
perspective-origin: inherit;
perspective-origin: initial;
perspective-origin: revert;
perspective-origin: revert-layer;
perspective-origin: unset;
```

### Values

- _x-position_
  - : Indicates the position of the abscissa of the _vanishing point_. It can have one of the following values:
    - [&lt;length-percentage&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the position as an absolute length value or relative to the width of the element. The value may be negative.
    - `left`, a keyword being a shortcut for the `0` length value.
    - `center`, a keyword being a shortcut for the `50%` percentage value.
    - `right`, a keyword being a shortcut for the `100%` percentage value.

- _y-position_
  - : Indicates the position of the ordinate of the _vanishing point_. It can have one of the following values:
    - [&lt;length-percentage&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) indicating the position as an absolute length value or relative to the height of the element. The value may be negative.
    - `top`, a keyword being a shortcut for the `0` length value.
    - `center`, a keyword being a shortcut for the `50%` percentage value.
    - `bottom`, a keyword being a shortcut for the `100%` percentage value.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/perspective-origin)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/perspective-origin)

## Examples

### Changing the perspective origin

An example showing how to change `perspective-origin` is given in [Using CSS transforms > Changing the perspective origin](Web-CSS-Guides-Transforms-Using--ad5981b56f.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/perspective-origin)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/perspective-origin)

## See also

- [Using CSS Transforms](Web-CSS-Guides-Transforms-Using--ad5981b56f.md)
- [transform-style](Web-CSS-Reference-Properties-transform-style--5cd95aa351.md)
- [transform-function](Web-CSS-Reference-Values-transform-function--b633cc70ef.md)
- [perspective](https://developer.mozilla.org/en-US/docs/Web/CSS/perspective)
- [`transform: perspective()`](Web-CSS-Reference-Values-transform-function-perspective--ade523d515.md) function
