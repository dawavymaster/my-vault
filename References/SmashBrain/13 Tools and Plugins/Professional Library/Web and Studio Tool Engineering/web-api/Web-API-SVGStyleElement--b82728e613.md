---
title: MDN — SVGStyleElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e50d373940c43cbbaebfbc25311b5a783f057b8039e2ca583733cfbb7fbacf63
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 537
---

# MDN — SVGStyleElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) · [Document: createElement() method](Web-API-Document-createElement--9564d3a467.md) · [Document: createElementNS() method](Web-API-Document-createElementNS--231977e422.md) · [Document: getElementById() method](Web-API-Document-getElementById--c9318a2dca.md) · [Document: getElementsByTagName() method](Web-API-Document-getElementsByTagName--1bbc914679.md) · [Document: querySelector() method](Web-API-Document-querySelector--9e4e04059a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgstyleelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgstyleelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGStyleElement`

## Reference text

The **`SVGStyleElement`** interface corresponds to the SVG [style](../web-svg/Web-SVG-Reference-Element-style--eb96a12ac9.md) element.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement)

## Instance properties

_This interface also inherits properties from its parent interface, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

- [SVGStyleElement.type](https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement/type) *[deprecated]*
  - : A string corresponding to the [type](../web-svg/Web-SVG-Reference-Attribute-type--363e247f95.md) attribute of the given element.

- [SVGStyleElement.media](Web-API-SVGStyleElement-media--0416f70586.md)
  - : A string corresponding to the [media](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/media) attribute of the given element.

- [SVGStyleElement.title](Web-API-SVGStyleElement-title--4027cac494.md)
  - : A string corresponding to the [`title`](../web-svg/Web-SVG-Reference-Element-style--eb96a12ac9.md) attribute of the given element.

- [SVGStyleElement.sheet](https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement/sheet) *[read-only]*
  - : Returns the [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) object associated with the given element, or `null` if there is none.

- [SVGStyleElement.disabled](Web-API-SVGStyleElement-disabled--789c9e145a.md)
  - : A boolean value indicating whether or not the associated stylesheet is disabled.

## Instance methods

_This interface doesn't implement any specific methods, but inherits methods from its parent interface, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

## Examples

### Dynamically adding an SVG style element

To dynamically create an SVG style element (`SVGStyleElement`), you need to use [`Document.createElementNS()`](Web-API-Document-createElementNS--231977e422.md), specifying a `style` element in the SVG namespace.

> [!NOTE]
> [`Document.createElement()`](Web-API-Document-createElement--9564d3a467.md) can't be used to create SVG style elements (it returns an [`HTMLStyleElement`](Web-API-HTMLStyleElement--5cb618ea4a.md)).

Given the following SVG element:

```html
<svg
  xmlns="http://www.w3.org/2000/svg"
  xmlns:xlink="http://www.w3.org/1999/xlink">
  <circle cx="50" cy="50" r="25" />
</svg>
```

You can create an SVG style element as shown:

```js
// Get the SVG element object by tag name
const svg = document.querySelector("svg");

// Create the `style` element in the SVG namespace
const style = document.createElementNS("http://www.w3.org/2000/svg", "style");
const node = document.createTextNode("circle { fill: red; }");
style.appendChild(node);

// Append the style element to the SVG element
svg.appendChild(style);
```

### Accessing an existing SVG style

You can access an SVG style element that was defined in HTML (or an SVG file) using the normal HTML methods for getting tags, ids, and so on.
These include: [Document.getElementsByTagName()](Web-API-Document-getElementsByTagName--1bbc914679.md), [Document.getElementById()](Web-API-Document-getElementById--c9318a2dca.md), [Document.querySelector()](Web-API-Document-querySelector--9e4e04059a.md), [Document.querySelectorAll()](Web-API-Document-querySelectorAll--02146c012d.md), and so on.

For example, consider the HTML below that defines an SVG file with a style element.

```html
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

To fetch the first `style` element in the first `svg` element, you might use [Document.querySelector()](Web-API-Document-querySelector--9e4e04059a.md) as shown below.

```js
const svg = document.querySelector("svg");
const style = svg.querySelector("style");
```

Alternatively, you can could use [Document.getElementById()](Web-API-Document-getElementById--c9318a2dca.md), specifying the tag id:

```js
const svg = document.querySelector("svg");
const style = svg.getElementById("circle_style_id");
```

Or just get the element from document by id (in this case using `document.querySelector()`):

```js
const style = document.querySelector("#circle_style_id");
```

## Getting and setting properties

This example demonstrates how to get and set the properties of a style element, which in this case was specified in an SVG definition.

### HTML

The HTML contains an SVG definition for a [`<circle>`](../web-svg/Web-SVG-Reference-Element-circle--f7e216ea62.md) with a [`<style>`](../web-svg/Web-SVG-Reference-Element-style--eb96a12ac9.md) element, along with an HTML [`<button>`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element that will be used to enable and disable the style, and an HTML [`<textarea>`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element for logging the property values.

```html
<button>Disable</button>
<textarea id="log" rows="6" cols="90"></textarea>
<svg
  xmlns="http://www.w3.org/2000/svg"
  xmlns:xlink="http://www.w3.org/1999/xlink">
  <style id="circle_style_id" media="(width >= 600px)">
    circle {
      fill: gold;
      stroke: green;
      stroke-width: 3px;
    }
  </style>
  <circle cx="60" cy="60" r="50" />
</svg>
```

Note that above we have set the `media` attribute on the `style` tag.
We have not set `type` as it is deprecated, or `disabled` because there is no such attribute (only the property on the element).

### JavaScript

The code below gets the `style` element (an `SVGStyleElement`) using its id.

```js
const svg = document.querySelector("svg");
const style = svg.getElementById("circle_style_id");
```

We then add a function to log the style properties.
This is called after initialization, whenever the frame resizes, and if the button is pressed.

```js
// Get logging text area
const log = document.getElementById("log");

function setLogText() {
  // Log current values of properties
  log.value = `style.media: ${style.media} (frame width: ${window.innerWidth})\n`; // 'all' by default
  log.value += `style.title: ${style.title}\n`; // no default value
  log.value += `style.disabled: ${style.disabled}\n`; // 'false' by default
  log.value += `style.type: ${style.type}\n`; // deprecated (do not use)
  log.value += `style.sheet.rules[0].cssText: ${style.sheet.rules[0].cssText}\n`;
}

// Log initial property values
setLogText();

// Log when the frame resizes
addEventListener("resize", () => {
  setLogText();
});
```

Last of all we set an event handler for the button.
When the button is clicked the [disabled](Web-API-SVGStyleElement-disabled--789c9e145a.md) property is toggled.
This also updates the log and the button text.

```js
const button = document.querySelector("button");

button.addEventListener("click", () => {
  style.disabled = !style.disabled;
  button.textContent = style.disabled ? "Enable" : "Disable";

  // Log after button presses
  setLogText();
});
```

### Result

The result is shown below.
Toggle the button to enable and disable the SVG style element.
If the SVG style is not disabled, you can also resize the window width to see the effect of the `media` property on the style when the frame holding the live example is 600px wide.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGStyleElement)

## See also

- [HTMLStyleElement](Web-API-HTMLStyleElement--5cb618ea4a.md)
