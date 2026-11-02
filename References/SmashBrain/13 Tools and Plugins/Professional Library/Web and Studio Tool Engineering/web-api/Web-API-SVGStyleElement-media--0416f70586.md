---
title: 'MDN — SVGStyleElement: media property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement/media
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e9f83c6f6befcffac09689dea44f2066e53e3b49ae592e81d693ec95fc98e01e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 349
---

# MDN — SVGStyleElement: media property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [<circle>](../web-svg/Web-SVG-Reference-Element-circle--f7e216ea62.md) · [<style>](../web-svg/Web-SVG-Reference-Element-style--eb96a12ac9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement/media) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgstyleelement/media/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgstyleelement/media/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGStyleElement.media`

## Reference text

The **`SVGStyleElement.media`** property is a media query string corresponding to the [`media`](../web-svg/Web-SVG-Reference-Element-style--eb96a12ac9.md) attribute of the given SVG style element.

The query must be matched for the style to apply.

## Value

A string defining a valid media query list with one or more comma separated values.
For example `"screen, print"`, or `"all"` (the default).

The value is initialized with the string specified in the corresponding style's [`media`](../web-svg/Web-SVG-Reference-Element-style--eb96a12ac9.md) attribute.

## Examples

This example demonstrates programmatically getting and setting the media property on a style that was defined in an SVG definition.

### HTML

The HTML contains an SVG definition for a [`<circle>`](../web-svg/Web-SVG-Reference-Element-circle--f7e216ea62.md) with a [`<style>`](../web-svg/Web-SVG-Reference-Element-style--eb96a12ac9.md) element that is conditional on the media query `"(width >= 600px)"`.
We also define a `button` that will be used to display the current style and change the style.

```html
<button>Media unknown</button>
<svg
  xmlns="http://www.w3.org/2000/svg"
  xmlns:xlink="http://www.w3.org/1999/xlink">
  <circle cx="60" cy="60" r="50" />
</svg>
```

### JavaScript

The code below gets the `style` element (an `SVGStyleElement`) using its id.

```js
const svg = document.querySelector("svg");
// Create the `style` element in the SVG namespace
const style = document.createElementNS("http://www.w3.org/2000/svg", "style");
const node = document.createTextNode("circle { fill: red; }");
svg.appendChild(style);
style.appendChild(node);
```

We then add a function to set the button text to show the current value of the style's `media` property along with the current window width.
This function is called to set the initial button text, and also when the window is resized or the button is pressed.
The button event handler also sets the value of the style's `media` property.

```js
const button = document.querySelector("button");

function setButtonText() {
  button.textContent = `Media: ${style.media} (Width: ${window.innerWidth})`;
}
setButtonText();

addEventListener("resize", () => {
  setButtonText();
});

button.addEventListener("click", () => {
  style.media = "(width >= 700px)";
  setButtonText();
});
```

### Result

The result is shown below.
The button text shows the value of the media attribute originally applied to the SVG style along with the width of the current frame (since the code is run in a frame).
Shrink the width of the frame to the media query width shown in the button to watch the style being applied.
Press the button to toggle the value of the `media` property on the style (which will be reflected on the button).

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement/media)

> [!NOTE]
> The `media` property may be set to any string, but will be ignored if the string is not a valid media query.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement/media)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement/media)

## See also

- [HTMLStyleElement.media](https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement/media)
