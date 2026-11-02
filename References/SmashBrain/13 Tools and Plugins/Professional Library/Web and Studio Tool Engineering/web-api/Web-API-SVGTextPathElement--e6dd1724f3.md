---
title: MDN — SVGTextPathElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGTextPathElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ce7edfb2114be67ccea813d148d818e04d54d8f9c72c7b7e707f6ec62be03973
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 512
---

# MDN — SVGTextPathElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGTextContentElement](Web-API-SVGTextContentElement--165ff3b6ae.md) · [SVGTextPathElement: method property](Web-API-SVGTextPathElement-method--2224999780.md) · [SVGTextPathElement: spacing property](Web-API-SVGTextPathElement-spacing--d14fab1a69.md) · [href](../web-svg/Web-SVG-Reference-Attribute-href--2c62bf6c53.md) · [method](../web-svg/Web-SVG-Reference-Attribute-method--c5bd7318d7.md) · [path](../web-svg/Web-SVG-Reference-Attribute-path--124fb9ba48.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextPathElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgtextpathelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgtextpathelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGTextPathElement`

## Reference text

The **`SVGTextPathElement`** interface corresponds to the [textPath](../web-svg/Web-SVG-Reference-Element-textPath--757425084c.md) element.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextPathElement)

## Instance properties

_This interface also inherits properties from its parent interface, [SVGTextContentElement](Web-API-SVGTextContentElement--165ff3b6ae.md)._

- [SVGTextPathElement.href](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextPathElement/href) *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) corresponding to the [href](../web-svg/Web-SVG-Reference-Attribute-href--2c62bf6c53.md) or [xlink:href](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:href) attribute of the given element.
- [SVGTextPathElement.side](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextPathElement/side) *[read-only]* *[experimental]* [Upstream template: non-standard_inline]
  - : An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) corresponding to the [side](../web-svg/Web-SVG-Reference-Attribute-side--e341af8323.md) attribute of the given element.
    Allowed values are specified by the [`TEXTPATH_SIDETYPE_*`](#textpath_sidetype_unknown) constants defined on this interface.
- [SVGTextPathElement.startOffset](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextPathElement/startOffset) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the X component of the [startOffset](../web-svg/Web-SVG-Reference-Attribute-startOffset--6736e7e2c2.md) attribute of the given element.
- [SVGTextPathElement.method](Web-API-SVGTextPathElement-method--2224999780.md) *[read-only]*
  - : An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) corresponding to the [method](../web-svg/Web-SVG-Reference-Attribute-method--c5bd7318d7.md) attribute of the given element.
    Allowed values are specified by the [`TEXTPATH_METHODTYPE_*`](#textpath_methodtype_unknown) constants defined on this interface.
- [SVGTextPathElement.spacing](Web-API-SVGTextPathElement-spacing--d14fab1a69.md) *[read-only]*
  - : An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) corresponding to the [spacing](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/spacing) attribute of the given element.
    Allowed values are specified by the [`TEXTPATH_SPACINGTYPE_*`](#textpath_spacingtype_unknown) constants defined on this interface.

## Instance methods

_This interface does not provide any specific methods, but implements those of its parent, [SVGTextContentElement](Web-API-SVGTextContentElement--165ff3b6ae.md)._

## Static properties

- `TEXTPATH_METHODTYPE_UNKNOWN` (0)
  - : The type is not one of predefined types.
    It is invalid to attempt to define a new value of this type or to attempt to switch an existing value to this type.
- `TEXTPATH_METHODTYPE_ALIGN` (1)
  - : Corresponds to the value `align`.
- `TEXTPATH_METHODTYPE_STRETCH` (2)
  - : Corresponds to the value `stretch`.
- `TEXTPATH_SPACINGTYPE_UNKNOWN` (0)
  - : The type is not one of predefined types.
    It is invalid to attempt to define a new value of this type or to attempt to switch an existing value to this type.
- `TEXTPATH_SPACINGTYPE_AUTO` (1)
  - : Corresponds to the value `auto`.
- `TEXTPATH_SPACINGTYPE_EXACT` (2)
  - : Corresponds to the value `exact`.
- `TEXTPATH_SIDETYPE_UNKNOWN` (0)
  - : The type is not one of the predefined types.
    It is invalid to attempt to define a new value of this type or to attempt to switch an existing value to this type.
- `TEXTPATH_SIDETYPE_LEFT` (1)
  - : Corresponds to the value `left`.
- `TEXTPATH_SIDETYPE_RIGHT` (2)
  - : Corresponds to the value `right`.

## Examples

### Basic usage

This example shows how you can set and get the properties of an `SVGTextPathElement`.

#### HTML

First we define the SVG and associated CSS to draw a path with text drawn along it (this is a near-copy of the SVG in the [`path`](../web-svg/Web-SVG-Reference-Attribute-path--124fb9ba48.md) attribute topic).

```css hidden
html,
body,
svg {
  height: 400px;
  width: auto; /* Keeps the aspect ratio */
}
```

```html
<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
  <!-- to hide the path, it is usually wrapped in a <defs> element -->
  <!-- <defs> -->
  <path
    id="MyPath"
    fill="none"
    stroke="red"
    d="M10,90 Q90,90 90,45 Q90,10 50,10 Q10,10 10,40 Q10,70 45,70 Q70,70 75,50" />

  <text>
    <textPath href="#MyPath">Quick brown fox jumps over the lazy dog.</textPath>
  </text>
</svg>
```

We also add a button for toggling the `side` property in order to change what side of the path the text is drawn on.
Note that there is also hidden logging code that is not relevant to the example.

```html
<button id="toggleBtn">Toggle side</button>
```

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 120px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

#### JavaScript

The code below toggles the `side.baseVal` property on the `textPath`, causing the text to swap sides.

First we define a function to log each of the properties of the path element, and call it to log the initial state on load.
The `side.baseVale` property is logged first, and demonstrates how the enumerated constants may be read and interpreted (this is done in a `try...catch` block, because `side` is not supported in all browsers).
The other properties of the text path are also logged, but as raw values of their associated `baseVal` property.

```js
const textPath = document.querySelector("textPath");

function logPathBaseVal() {
  // Log the baseVal for each property
  log("LOG:");

  try {
    let side;

    if (textPath.side.baseVal === SVGTextPathElement.TEXTPATH_SIDETYPE_RIGHT) {
      side = "right";
    } else if (
      textPath.side.baseVal === SVGTextPathElement.TEXTPATH_SIDETYPE_LEFT
    ) {
      side = "left";
    } else if (
      textPath.side.baseVal === SVGTextPathElement.TEXTPATH_SIDETYPE_UNKNOWN
    ) {
      side = "unknown";
    } else {
      side = "unexpected value";
    }
    log(` Current side: ${side}`);
  } catch {
    log(`side property is not supported in this browser`);
  }

  log(` href: ${textPath.href.baseVal}`);
  log(` method: ${textPath.method.baseVal}`);
  log(` spacing: ${textPath.spacing.baseVal}`);
  log(` startOffset: ${textPath.startOffset.baseVal}`);
}

// Log the initial state on load
logPathBaseVal();
```

The toggle button event handler code is shown below This reads the current value of the `side.baseVal` property, and toggles the value to match the other side.
It then logs the current state.

```js
// Toggle the side when the button is clicked
toggleBtn.addEventListener("click", () => {
  try {
    if (textPath.side.baseVal === SVGTextPathElement.TEXTPATH_SIDETYPE_RIGHT) {
      // Change to left
      textPath.side.baseVal = SVGTextPathElement.TEXTPATH_SIDETYPE_LEFT;
    } else {
      // Change to right
      textPath.side.baseVal = SVGTextPathElement.TEXTPATH_SIDETYPE_RIGHT;
    }

    // Log the updated state
    logPathBaseVal();
  } catch (e) {
    log("Setting the side property is not supported in this browser.");
  }
});
```

#### Result

Press the button to toggle the states.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextPathElement)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextPathElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextPathElement)

## See also

- [textPath](../web-svg/Web-SVG-Reference-Element-textPath--757425084c.md)
