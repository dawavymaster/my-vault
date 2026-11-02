---
title: 'MDN — SVGStyleElement: disabled property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement/disabled
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 03e5e64051a686b909bed299fc2e004ab1596c63e3c12caae40448c5c566ae61
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 497
---

# MDN — SVGStyleElement: disabled property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: createElement() method](Web-API-Document-createElement--9564d3a467.md) · [Document: createElementNS() method](Web-API-Document-createElementNS--231977e422.md) · [HTMLStyleElement: disabled property](Web-API-HTMLStyleElement-disabled--28fab0e0ce.md) · [<circle>](../web-svg/Web-SVG-Reference-Element-circle--f7e216ea62.md) · [<style>](../web-svg/Web-SVG-Reference-Element-style--eb96a12ac9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement/disabled) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgstyleelement/disabled/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgstyleelement/disabled/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGStyleElement.disabled`

## Reference text

The **`SVGStyleElement.disabled`** property can be used to get and set whether the stylesheet is disabled (`true`) or not (`false`).

Note that there is no corresponding `disabled` attribute on the [SVG `<style>` element](../web-svg/Web-SVG-Reference-Element-style--eb96a12ac9.md).

## Value

Returns `true` if the stylesheet is disabled, or there is no associated stylesheet; otherwise `false`.
The value is `false` by default (if there is an associated stylesheet).

The property can be used to enable or disable an associated stylesheet.
Setting the property to `true` when there is no associated stylesheet has no effect.

## Examples

### Disabling a style defined in the SVG

This example demonstrates programmatically setting the disabled property on a style that was defined in the HTML SVG definition.

#### HTML

The HTML contains an SVG definition for a [`<circle>`](../web-svg/Web-SVG-Reference-Element-circle--f7e216ea62.md) with a [`<style>`](../web-svg/Web-SVG-Reference-Element-style--eb96a12ac9.md) element, along with a button that will be used to disable the style.

```html
<button>Enable</button>
<svg
  xmlns="http://www.w3.org/2000/svg"
  xmlns:xlink="http://www.w3.org/1999/xlink">
  <style id="circle_style_id">
    circle {
      fill: gold;
      stroke: green;
      stroke-width: 3px;
    }
  </style>
  <circle cx="50" cy="50" r="25" />
</svg>
```

#### JavaScript

The code below gets the `style` element (an `SVGStyleElement`) using its id, and then sets it as disabled.
The style already exists because it is defined in the SVG, so this should succeed.

```js
const svg = document.querySelector("svg");
const style = svg.getElementById("circle_style_id");
style.disabled = true;
```

We then add an event handler for the button that toggles the disabled state and button text.

```js
const button = document.querySelector("button");

button.addEventListener("click", () => {
  style.disabled = !style.disabled;
  button.textContent = style.disabled ? "Enable" : "Disable";
});
```

#### Result

The result is shown below.
Press the button to toggle the `disabled` property on the style used for the circle.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement/disabled)

### Disabling a programmatically defined style

This example is very similar to the one above, except that the style is defined programmatically.

Note that you can have multiple styles applied both in SVG source and programmatically.
This example is primarily provided to demonstrate how to create the style externally, and show at what point the style can be disabled.

#### HTML

The HTML is similar to the previous case, but the SVG definition does not include any default styling.

```html
<button>Enable</button>
<svg
  xmlns="http://www.w3.org/2000/svg"
  xmlns:xlink="http://www.w3.org/1999/xlink">
  <circle cx="50" cy="50" r="25" />
</svg>
```

#### JavaScript

First we create the new SVG style node.
This is done by first creating a style element in the SVG namespace using [`Document.createElementNS()`](Web-API-Document-createElementNS--231977e422.md), creating and appending a text node with the style definition, and then appending the node to the SVG defined above.

> [!NOTE]
> You must use [`Document.createElementNS()`](Web-API-Document-createElementNS--231977e422.md) and not [`Document.createElement()`](Web-API-Document-createElement--9564d3a467.md) to create the style, or by default you'll create the equivalent HTML style element.

```js
const svg = document.querySelector("svg");

// Create the `style` element in the SVG namespace
const style = document.createElementNS("http://www.w3.org/2000/svg", "style");
const node = document.createTextNode("circle { fill: red; }");
svg.appendChild(style);
style.appendChild(node);
```

Then we disable the style.
Note that this is the earliest point at which setting the property to `true` will succeed.
Before this point the SVG did not have a style associated, and so the value defaults to `false`.

```js
// Disable the style
style.disabled = true;
```

Last of all we add an event handler for the button that toggles the disabled state and button text (this is the same as in the previous example).

```js
const button = document.querySelector("button");

button.addEventListener("click", () => {
  style.disabled = !style.disabled;
  button.textContent = style.disabled ? "Enable" : "Disable";
});
```

#### Result

The result is shown below.
Press the button to toggle the `disabled` state on the style used for the circle.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement/disabled)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement/disabled)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement/disabled)

## See also

- [HTMLStyleElement.disabled](Web-API-HTMLStyleElement-disabled--28fab0e0ce.md)
