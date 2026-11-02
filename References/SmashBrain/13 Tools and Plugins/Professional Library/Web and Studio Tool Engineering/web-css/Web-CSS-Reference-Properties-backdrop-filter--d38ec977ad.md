---
title: MDN — `backdrop-filter` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/backdrop-filter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d53e142958081dfe231accb085c8eee5733d0fc7f1de76e3750af34e9b694c2a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 361
---

# MDN — `backdrop-filter` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS compositing and blending](Web-CSS-Guides-Compositing_and_blending--2215d667ae.md) · [CSS filter effects](Web-CSS-Guides-Filter_effects--8f67c27474.md) · [`clip-path` CSS property](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) · [`filter` CSS property](Web-CSS-Reference-Properties-filter--8043f060d3.md) · [`mask` CSS property](Web-CSS-Reference-Properties-mask--77707bece2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/backdrop-filter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/backdrop-filter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/backdrop-filter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.backdrop-filter`

## Reference text

The **`backdrop-filter`** [CSS](Web-CSS--2f6ea8623d.md) property lets you apply graphical effects such as blurring or color shifting to the area behind an element. Because it applies to everything _behind_ the element, to see the effect the element or its background needs to be transparent or partially transparent.

[MDN InteractiveExample — CSS Demo: backdrop-filter()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/backdrop-filter)

```css interactive-example-choice
backdrop-filter: blur(10px);
```

```css interactive-example-choice
backdrop-filter: invert(80%);
```

```css interactive-example-choice
backdrop-filter: sepia(90%);
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="example-container">
    <div id="example-element">Example</div>
  </div>
</section>
```

```css interactive-example
.example-container {
  background-image: url("/shared-assets/images/examples/balloon.jpg");
  background-size: cover;
  width: 200px;
  height: 200px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: black;
}

#example-element {
  font-weight: bold;
  flex: 1;
  text-align: center;
  padding: 20px 10px;
  background-color: rgb(255 255 255 / 0.2);
}
```

## Syntax

```css
/* Keyword value */
backdrop-filter: none;

/* URL to SVG filter */
backdrop-filter: url("common-filters.svg#filter");

/* <filter-function> values */
backdrop-filter: blur(2px);
backdrop-filter: brightness(60%);
backdrop-filter: contrast(40%);
backdrop-filter: drop-shadow(4px 4px 10px blue);
backdrop-filter: grayscale(30%);
backdrop-filter: hue-rotate(120deg);
backdrop-filter: invert(70%);
backdrop-filter: opacity(20%);
backdrop-filter: sepia(90%);
backdrop-filter: saturate(80%);

/* Multiple filters */
backdrop-filter: url("filters.svg#filter") blur(4px) saturate(150%);

/* Global values */
backdrop-filter: inherit;
backdrop-filter: initial;
backdrop-filter: revert;
backdrop-filter: revert-layer;
backdrop-filter: unset;
```

### Values

- `none`
  - : No filter is applied to the backdrop.
- `<filter-value-list>`
  - : A space-separated list of [filter-function](Web-CSS-Reference-Values-filter-function--616cecbe21.md)s or an [SVG filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) that will be applied to the backdrop. CSS `<filter-function>`s include [blur()](Web-CSS-Reference-Values-filter-function-blur--c98ddae4aa.md), [brightness()](Web-CSS-Reference-Values-filter-function-brightness--ad8fcd467f.md), [contrast()](Web-CSS-Reference-Values-filter-function-contrast--eb7751eb78.md), [drop-shadow()](Web-CSS-Reference-Values-filter-function-drop-shadow--1ba5a91418.md), [grayscale()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/grayscale), [hue-rotate()](Web-CSS-Reference-Values-filter-function-hue-rotate--a69ba3224e.md), [invert()](Web-CSS-Reference-Values-filter-function-invert--dc6a59bbc1.md), [opacity()](Web-CSS-Reference-Values-filter-function-opacity--9796d6f08a.md), [saturate()](Web-CSS-Reference-Values-filter-function-saturate--9880f6ee30.md), and [sepia()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/sepia).

## Description

The `backdrop-filter` property applies filter effects to the pixels painted _behind_ an element, up to the nearest ancestor that is a **backdrop root**. Content above the backdrop root is not affected.

### Backdrop root

A backdrop root is an element that establishes a boundary for `backdrop-filter` effects. The following elements are backdrop roots:

- The root element ([html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md))
- An element with a [filter](Web-CSS-Reference-Properties-filter--8043f060d3.md) value other than `none`
- An element with an [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) value less than `1`
- An element with a [mask](Web-CSS-Reference-Properties-mask--77707bece2.md), [mask-image](Web-CSS-Reference-Properties-mask-image--54a17646ca.md), [mask-border](Web-CSS-Reference-Properties-mask-border--db2ced127e.md), or [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) value other than `none`
- An element with a `backdrop-filter` value other than `none`
- An element with a [mix-blend-mode](Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md) value other than `normal`
- An element with [will-change](Web-CSS-Reference-Properties-will-change--12f5db4229.md) set to any of the above properties

This means that if a parent element has `opacity: 0.9`, it becomes a backdrop root and any child's `backdrop-filter` will only blur the content between that parent and the child - not the content behind the parent. This is a common source of confusion when `backdrop-filter` appears to have no visible effect despite being correctly applied.

The following example demonstrates how backdrop roots affect `backdrop-filter`. The first container has `will-change: opacity`, making it a backdrop root - notice that the blur circle only affects the text and square inside the container, not the checkered background behind it. The second container is not a backdrop root, so its blur circle affects everything behind it, including the page background.

```html
<div class="parent backdrop-root">
  <div class="text">Text</div>
  <div class="square"></div>
  <div class="overlay"></div>
</div>
<div class="parent">
  <div class="text">Text</div>
  <div class="square"></div>
  <div class="overlay"></div>
</div>
```

```css
body {
  display: flex;
  column-gap: 16px;
  padding: 16px;
  background-image: conic-gradient(
    gray 90deg,
    silver 90deg 180deg,
    gray 180deg 270deg,
    silver 270deg
  );
  background-size: 32px 32px;
}

.parent {
  position: relative;
  width: 256px;
  height: 256px;
}

.backdrop-root {
  outline: 2px solid crimson;
  will-change: opacity;
}

.square {
  position: absolute;
  top: 35px;
  left: 40%;
  width: 25%;
  height: 25%;
  border: 10px solid white;
}

.text {
  position: absolute;
  left: 40%;
  color: white;
  font-size: 32px;
  font-weight: 500;
  text-align: center;
  line-height: 256px;
  filter: blur(1px);
}

.overlay {
  position: absolute;
  top: 25%;
  left: 50%;
  width: 50%;
  height: 50%;
  outline: 3px solid gainsboro;
  border-radius: 9999px;
  backdrop-filter: blur(10px);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/backdrop-filter)

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/backdrop-filter)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/backdrop-filter)

## Examples

### CSS

```css
.box {
  background-color: rgb(255 255 255 / 30%);
  backdrop-filter: blur(10px);
}

body {
  background-image: url("anemones.jpg");
}
```

```css hidden
html,
body {
  height: 100%;
  width: 100%;
}

.container {
  background-size: cover;
  align-items: center;
  display: flex;
  justify-content: center;
  height: 100%;
  width: 100%;
}
.box {
  border-radius: 5px;
  font-family: sans-serif;
  text-align: center;
  max-width: 50%;
  max-height: 50%;
  padding: 20px 40px;
}
```

### HTML

```html
<div class="container">
  <div class="box">
    <p>backdrop-filter: blur(10px)</p>
  </div>
</div>
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/backdrop-filter)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/backdrop-filter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/backdrop-filter)

## See also

- [filter](Web-CSS-Reference-Properties-filter--8043f060d3.md)
- [filter-function](Web-CSS-Reference-Values-filter-function--616cecbe21.md)
- [background-blend-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/background-blend-mode), [mix-blend-mode](Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md)
- [CSS filter effects](Web-CSS-Guides-Filter_effects--8f67c27474.md)
- [CSS compositing and blending](Web-CSS-Guides-Compositing_and_blending--2215d667ae.md)
