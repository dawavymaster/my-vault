---
title: MDN — textLength
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/textLength
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 865d036e03273d84308b56d34f5db94a4573a5cc58c0488518d296334a8476f4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 507
---

# MDN — textLength

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: getElementById() method](../web-api/Web-API-Document-getElementById--c9318a2dca.md) · [Element: input event](../web-api/Web-API-Element-input_event--250b05ab6d.md) · [EventTarget: addEventListener() method](../web-api/Web-API-EventTarget-addEventListener--62919e8c7d.md) · [SVGLength](../web-api/Web-API-SVGLength--2a10c9d440.md) · [`<number>` CSS type](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md) · [`<div>` HTML content division element](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/textLength) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/textlength/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/textlength/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `['svg.elements.text.textLength', 'svg.elements.textPath.textLength', 'svg.elements.tspan.textLength']`

## Reference text

The **`textLength`** attribute, available on SVG [text](Web-SVG-Reference-Element-text--d3ea856586.md) and [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md) elements, lets you specify the width of the space into which the text will draw. The [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) will ensure that the text does not extend farther than that distance, using the method or methods specified by the [lengthAdjust](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/lengthAdjust) attribute. By default, only the spacing between characters is adjusted, but the glyph size can also be adjusted if you change `lengthAdjust`.

By using `textLength`, you can ensure that your SVG text displays at the same width regardless of conditions including web fonts failing to load (or not having loaded yet).

You can use this attribute with the following SVG elements:

- [text](Web-SVG-Reference-Element-text--d3ea856586.md)
- [textPath](Web-SVG-Reference-Element-textPath--757425084c.md)
- [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md)

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 200 60" xmlns="http://www.w3.org/2000/svg">
  <text y="20" textLength="6em">Small text length</text>
  <text y="40" textLength="120%">Big text length</text>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/textLength)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) |
        [number](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md)
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td>None</td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `<length-percentage>`
  - : This value specifies the width of the space the text will be adjusted to occupy as absolute length or percentage.
- `<number>`
  - : A numeric value outlines a length referring to the units of the current coordinate system.

## Interactive example

This example presents text you can resize using an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element of type [`"range"`](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md).

### CSS

```css
.controls {
  font:
    16px "Open Sans",
    "Arial",
    sans-serif;
}
```

### SVG

Let's start with the SVG. It's pretty basic, with a 1000-by-300 pixel space mapped into a 10 centimeter by 3 centimeter box.

```html
<svg
  width="10cm"
  height="3cm"
  viewBox="0 0 1000 300"
  xmlns="http://www.w3.org/2000/svg">
  <rect
    x="1"
    y="1"
    width="998"
    height="298"
    fill="none"
    stroke="green"
    stroke-width="2" />

  <text
    id="hello"
    x="10"
    y="150"
    font-family="sans-serif"
    font-size="60"
    fill="green">
    Hello world!
  </text>
</svg>
```

First, a [rect](Web-SVG-Reference-Element-rect--d2d983ef69.md) element is used to create and stroke a rectangle to contain the text. Then [text](Web-SVG-Reference-Element-text--d3ea856586.md) is used to create the text element itself, with an [id](Web-SVG-Reference-Attribute-id--f062a99cbc.md) of `"hello"`.

### HTML

The HTML includes two displayed elements contained inside a grouping [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md):

```html
<div class="controls">
  <input type="range" id="widthSlider" min="80" max="978" />
  <span id="widthDisplay"></span>
</div>
```

The [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element, of type `"range"`, is used to create the slider control the user will manipulate to change the width of the text. A [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) element of ID `"widthDisplay"` is provided to display the current width value.

### JavaScript

Finally, let's have a look at the JavaScript code. It starts by stashing references to the elements it will need to access, using [Document.getElementById()](../web-api/Web-API-Document-getElementById--c9318a2dca.md):

```js
const widthSlider = document.getElementById("widthSlider");
const widthDisplay = document.getElementById("widthDisplay");
const textElement = document.getElementById("hello");
const baseLength = Math.floor(textElement.textLength.baseVal.value);

widthSlider.value = baseLength;

widthSlider.addEventListener("input", (event) => {
  textElement.textLength.baseVal.newValueSpecifiedUnits(
    SVGLength.SVG_LENGTHTYPE_PX,
    widthSlider.valueAsNumber,
  );
  widthDisplay.innerText = widthSlider.value;
});

widthSlider.dispatchEvent(new Event("input"));
```

After fetching the element references, an [event listener](../web-api/Web-API-EventTarget-addEventListener--62919e8c7d.md) is established by calling [addEventListener()](../web-api/Web-API-EventTarget-addEventListener--62919e8c7d.md) on the slider control, to receive any [input](../web-api/Web-API-Element-input_event--250b05ab6d.md) events which occur. These events will be sent any time the slider's value changes, even if the user hasn't stopped moving it, so we can responsively adjust the text width.

When an `"input"` event occurs, we call `newValueSpecifiedUnits()` to set the value of `textLength` to the slider's new value, using the `SVGLength` interface's `SVG_LENGTHTYPE_PX` unit type to indicate that the value represents pixels. Note that we have to dive into `textLength` to get its `baseVal` property; `textLength` is stored as an [SVGLength](../web-api/Web-API-SVGLength--2a10c9d440.md) object, so we can't treat it like a plain number.

After updating the text width, the contents of the `widthDisplay` box are updated with the new value as well, and we're finished.

### Result

Here's what the example looks like. Try dragging the slider around to get a feel for what it does.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/textLength)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/textLength)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/textLength)

## See also

- SVG Tutorial: [Texts](Web-SVG-Tutorials-SVG_from_scratch-Texts--a599fda590.md)
- [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) and [SVGLength](../web-api/Web-API-SVGLength--2a10c9d440.md)
- [text](Web-SVG-Reference-Element-text--d3ea856586.md)
