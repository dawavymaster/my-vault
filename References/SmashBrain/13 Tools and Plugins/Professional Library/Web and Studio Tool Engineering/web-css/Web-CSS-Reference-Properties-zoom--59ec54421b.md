---
title: MDN — `zoom` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/zoom
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 01972ecf82b1b33509b10b32a83a3836f5fe9c8fbe4b0c285bc0497cb05e0463
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 463
---

# MDN — `zoom` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Custom properties (--*): CSS variables](Web-CSS-Reference-Properties--bc5a3da729.md) · [`transform` CSS property](Web-CSS-Reference-Properties-transform--5b65cb0acf.md) · [`transform-origin` CSS property](Web-CSS-Reference-Properties-transform-origin--61efa842a8.md) · [`writing-mode` CSS property](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) · [`<number>` CSS type](Web-CSS-Reference-Values-number--b3ba697ee0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/zoom) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/zoom/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/zoom/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.zoom`

## Reference text

The **`zoom`** [CSS](Web-CSS--2f6ea8623d.md) property can be used to control the magnification level of an element.
[transform: scale()](Web-CSS-Reference-Values-transform-function-scale--4bcdc86f93.md) can be used as an alternative to this property.

The `zoom` CSS property scales the targeted element, which can affect the page layout.
When scaling, the zoomed element scales from `top` and `center` when using the default [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md).

In contrast, an element scaled using [scale()](Web-CSS-Reference-Values-transform-function-scale--4bcdc86f93.md) will not cause layout recalculation or move other elements on the page.
If using `scale()` makes the contents larger than the containing element, then [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) comes into effect.
Additionally, elements adjusted using `scale()` transform from the `center` by default; this can be changed with the [transform-origin](Web-CSS-Reference-Properties-transform-origin--61efa842a8.md) CSS property.

## Syntax

```css
/* <percentage> values */
zoom: 50%;
zoom: 200%;

/* <number> values */
zoom: 1.1;
zoom: 0.7;

/* Non-standard keyword values */
zoom: normal;
zoom: reset;

/* Global values */
zoom: inherit;
zoom: initial;
zoom: revert;
zoom: revert-layer;
zoom: unset;
```

### Values

- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : Zoom factor. `100%` is equivalent to `normal`. Values larger than `100%` zoom in. Values smaller than `100%` zoom out.
- [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md)
  - : Zoom factor. Equivalent to the corresponding percentage (`1.0` = `100%` = `normal`). Values larger than `1.0` zoom in. Values smaller than `1.0` zoom out.

Two non-standard keyword values are not recommended. Check [browser compatibility](#browser_compatibility) data:

- `normal`
  - : Render the element at its normal size; equal to `zoom: 1`. Use the global [unset](Web-CSS-Reference-Values-unset--e193069961.md) keyword value instead.
- `reset`
  - : Resets the value to `zoom: 1` and prevents the element from being (de)magnified if the user applies non-pinch-based zooming (e.g., by pressing <kbd>Ctrl</kbd> \- <kbd>-</kbd> or <kbd>Ctrl</kbd> \+ <kbd>+</kbd> keyboard shortcuts) to the document.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/zoom)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/zoom)

## Examples

### Resizing paragraphs

In this example the paragraph elements are zoomed, on hovering a paragraph the `zoom` value is `unset`.

#### HTML

```html
<p class="small">Small</p>
<p class="normal">Normal</p>
<p class="big">Big</p>
```

#### CSS

```css hidden
body {
  display: flex;
  align-items: center;
  justify-content: space-around;
  height: 100vh;
}
```

```css
.small {
  zoom: 75%;
}
.normal {
  zoom: normal;
}
.big {
  zoom: 2.5;
}
p:hover {
  zoom: unset;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/zoom)

### Resizing elements

In this example the `div` elements are zoomed using the `normal`, `<percentage>`, and `<number>` values.

#### HTML

```html
<div id="a" class="circle"></div>
<div id="b" class="circle"></div>
<div id="c" class="circle"></div>
```

#### CSS

```css
div.circle {
  width: 25px;
  height: 25px;
  border-radius: 100%;
  vertical-align: middle;
  display: inline-block;
}
div#a {
  background-color: gold;
  zoom: normal; /* circle is 25px diameter */
}
div#b {
  background-color: green;
  zoom: 200%; /* circle is 50px diameter */
}
div#c {
  background-color: blue;
  zoom: 2.9; /* circle is 72.5px diameter */
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/zoom)

### Creating a zoom control

In this example a `select` field is used to change the zoom level of the element.

#### HTML

In this first block, of HTML, a `select` field is defined with the different `zoom` values to be used.

```html
<section class="controls">
  <label for="zoom"
    >Zoom level
    <select name="zoom" id="zoom">
      <option value="0.5">Extra Small</option>
      <option value="0.75">Small</option>
      <option value="normal" selected>Normal</option>
      <option value="1.5">Large</option>
      <option value="2">Extra Large</option>
    </select>
  </label>
</section>
```

In this second block a **not supported** message is added that will be hidden if the browser supports `zoom`.

```html
<p class="zoom-notice">CSS zoom is not supported</p>
```

The final block just defines the content that will be zoomed.

```html
<section class="content">
  <h1>This is the heading</h1>
  <p>
    Lorem ipsum dolor, sit amet consectetur adipisicing elit. Placeat inventore
    ea eveniet, fugiat in consequatur molestiae nostrum repellendus nam
    provident repellat officiis facilis alias facere obcaecati quos sunt
    voluptas! Iste.
  </p>
  <p>
    Lorem ipsum dolor, sit amet consectetur adipisicing elit. Placeat inventore
    ea eveniet, fugiat in consequatur molestiae nostrum repellendus nam
    provident repellat officiis facilis alias facere obcaecati quos sunt
    voluptas! Iste.
  </p>
</section>
```

#### CSS

In this first block, of CSS, we are setting the starting value for the `--zoom-level` using [custom properties](Web-CSS-Reference-Properties--bc5a3da729.md) and then using that as the value for `zoom` on the content block.

```css
html {
  --zoom-level: normal;
}
.content {
  max-width: 60ch;
  margin: auto;
  zoom: var(--zoom-level);
}
```

```css hidden
.controls,
.zoom-notice {
  display: flex;
  justify-content: space-around;
}
.zoom-notice {
  color: red;
}
```

In this final CSS block we are checking to see if the browser supports `zoom` and if so setting the **not supported** message to `display: none;`.

```css
@supports (zoom: 1) {
  .zoom-notice {
    display: none;
  }
}
```

#### JavaScript

This JavaScript watches for a change in the select field and sets the new value for `--zoom-level` on the content `section`, e.g., `style="--zoom-level: 1.5;"`.

```js
const zoomControl = document.querySelector("#zoom");
const content = document.querySelector(".content");
const updateZoom = () => {
  content.style = `--zoom-level: ${zoomControl.value}`;
};
zoomControl.addEventListener("change", updateZoom);
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/zoom)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/zoom)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/zoom)

## See also

- [`zoom` entry in CSS-Tricks' CSS Almanac](https://css-tricks.com/almanac/properties/z/zoom/)
- [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md)
- [scale](https://developer.mozilla.org/en-US/docs/Web/CSS/scale)
- [unset](Web-CSS-Reference-Values-unset--e193069961.md) keyword
- [Legacy `zoom` property](https://css-tricks.com/almanac/properties/z/zoom/) via CSS-Tricks (2013)
