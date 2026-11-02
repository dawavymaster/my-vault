---
title: 'MDN — HTMLElement: style property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/style
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a3106a64194f7c2e06b5413ef63123900be25910f0a750b741ad2b2ce24272e6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 667
---

# MDN — HTMLElement: style property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Camel case](../glossary/Glossary-Camel_case--68838eb0f0.md) · [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) · [CSSStyleDeclaration: getPropertyValue() method](Web-API-CSSStyleDeclaration-getPropertyValue--32d30748a0.md) · [CSSStyleDeclaration: setProperty() method](Web-API-CSSStyleDeclaration-setProperty--a73b22047e.md) · [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) · [Using dynamic styling information](Web-API-CSS_Object_Model-Using_dynamic_styling_information--60678c4eba.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/style) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/style/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/style/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLElement.style`

## Reference text

The read-only **`style`** property of the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface returns the _inline_ [`style`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/style) of an element in the form of a live [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) object.
This object can be used to get and set the inline styles of an element.

## Value

A live [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) object.

> [!NOTE]
> Earlier versions of the specification returned a [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md) (from which [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) is derived).
> See the [browser compatibility](#browser_compatibility) table for browser support information.

Although the `style` property itself is read-only in the sense that you can't replace the `CSSStyleProperties` object, you can still assign to the `style` property directly, which is equivalent to assigning to its [cssText](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/cssText) property. You can also modify the `CSSStyleProperties` object using the [setProperty()](Web-API-CSSStyleDeclaration-setProperty--a73b22047e.md) and [removeProperty()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/removeProperty) methods.

## Description

The values of the inline styles set in the element's [`style`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/style) attribute are reflected by corresponding properties of the returned [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) object.

> [!NOTE]
> [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) has dash-named and corresponding [camel-case](../glossary/Glossary-Camel_case--68838eb0f0.md) named properties for **all** [CSS properties](../web-css/Web-CSS-Reference-Properties--f760a64d3d.md) supported by the browser (not just those with inline styles).
> Properties that don't have a corresponding inline style are set to `""`.

Shorthand CSS properties of the element are expanded to their corresponding long-form properties.
For example, an element with style `"border-top: 1px solid black"` would be represented in the returned object by properties with the names [border-top](../web-css/Web-CSS-Reference-Properties-border-top--07fd6388c7.md) and `borderTop`, and the corresponding longhand properties [border-top-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-color) and `borderTopColor`, [border-top-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-style) and `borderTopStyle`, and [border-top-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-width) and `borderTopWidth`.

To add specific styles to an element without altering other style values, it is generally preferable to set individual properties on the [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md) object.
For example, you can write `element.style.backgroundColor = "red"`.
A style declaration is reset by setting it to `null` or an empty string, e.g., `element.style.color = null`.

The `style` property has the same priority in the CSS cascade as an inline style declaration set via the `style` attribute.

## Examples

### Basic usage

This code example shows how you can read the inline styles of an element.
In each case it reads the dash-named style properties using [getPropertyValue()](Web-API-CSSStyleDeclaration-getPropertyValue--32d30748a0.md) and gets the camel case properties using the dot operator.

#### HTML

First we define a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element and nested element that define different inline styles, using both shorthand and longhand form.

```html
<div style="font-weight: bold;">
  <div style="border-top: 1px solid blue; color: red;" id="elt">
    An example div
  </div>
  <pre id="log"></pre>
</div>
```

```css hidden
#log {
  height: 200px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

The following code gets the inner element, reads its style, and logs the dash-named and camel-case named CSS style properties.

```js
const element = document.getElementById("elt");
const elementStyle = element.style;

// Longhand styles
log(`"border-top" = '${elementStyle.getPropertyValue("border-top")}'`);
log(`"borderTop" = '${elementStyle.borderTop}'`);

// Expanded longhand styles
log(
  `"border-top-width" = '${elementStyle.getPropertyValue("border-top-width")}'`,
);
log(`"borderTopWidth" = '${elementStyle.borderTopWidth}'`);

log(
  `"border-top-style" = '${elementStyle.getPropertyValue("border-top-style")}'`,
);
log(`"borderTopStyle" = '${elementStyle.borderTopStyle}'`);

log(
  `"border-top-color" = '${elementStyle.getPropertyValue("border-top-color")}'`,
);
log(`"borderTopColor" = '${elementStyle.borderTopColor}'`);

// Original shorthand style
log(`"color" = '${elementStyle.getPropertyValue("color")}'`);
log(`"color" = '${elementStyle.color}'`);

// Defined on parent
log(`"font-weight" = '${elementStyle.getPropertyValue("font-weight")}'`);
log(`"fontWeight" = '${elementStyle.fontWeight}'`);
```

#### Results

The result is shown below.
In each case we see that the styles read using the dash and camel-case named properties are the same.
We also see that the [border-top](../web-css/Web-CSS-Reference-Properties-border-top--07fd6388c7.md) property corresponding to the element's `style` attribute is present, and that a longhand property is defined for each of its parts ([border-top-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-color), [border-top-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-style), and [border-top-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-width)).

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/style)

Note that `font-weight` is defined on the `CSSStyleProperties` (as are all other CSS properties, though we have not logged them).
However it is not an inline style for the nested element, so its value is set to the empty string (`""`).

### Enumerating style information

This example demonstrates how we can enumerate the dash-named properties of [CSSStyleProperties](Web-API-CSSStyleProperties--38b0ff3ae1.md).

#### HTML

First we define a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element and nested element that define different inline styles, using both shorthand and longhand form.
This is the same HTML as in the previous example.

```html
<div style="font-weight: bold;">
  <div style="border-top: 1px solid blue; color: red;" id="elt">
    An example div
  </div>
  <pre id="log"></pre>
</div>
```

```css hidden
#log {
  height: 100px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

The following code iterates the enumerable properties of the `CSSStyleProperties` and logs the result.

```js
const element = document.getElementById("elt");
const elementStyle = element.style;

// Loop through all the element's styles using `for...in`
for (const prop in elementStyle) {
  // Check the property belongs to the CSSStyleProperties instance
  // Ensure the property is a numeric index (indicating a dash-named/inline style)
  if (
    Object.hasOwn(elementStyle, prop) &&
    !Number.isNaN(Number.parseInt(prop, 10))
  ) {
    log(
      `${
        elementStyle[prop]
      } = '${elementStyle.getPropertyValue(elementStyle[prop])}`,
    );
  }
}
```

#### Results

The result is shown below.
Note that only the element's longhand CSS properties are enumerated values (the inline shorthand property is not enumerated).

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/style)

### Updating border style

```html
<div id="box"></div>

<button id="btn1">Make border 20px-wide</button>
<button id="btn2">Make border 5px-wide</button>
```

```css
#box {
  border: 5px solid green;
  width: 100px;
  height: 100px;
}
```

```js
function setBorderWidth(width) {
  document.getElementById("box").style.borderWidth = `${width}px`;
}

document.getElementById("btn1").addEventListener("click", () => {
  setBorderWidth(20);
});
document.getElementById("btn2").addEventListener("click", () => {
  setBorderWidth(5);
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/style)

### Manipulating styles

In this example, some basic style properties of an HTML paragraph element are accessed using the style object on the element and that object's CSS style properties, which can be retrieved and set from the DOM. In this case, you are manipulating the individual styles directly. You can also use [styleSheets](https://developer.mozilla.org/en-US/docs/Web/API/document/styleSheets) and their rules to change styles for whole documents.

```html
<p id="pid">Some text</p>
<p><button type="button">Change text</button></p>
```

```js
function changeText() {
  const p = document.getElementById("pid");

  p.style.color = "blue";
  p.style.fontSize = "18pt";
}

document.querySelector("button").addEventListener("click", () => {
  changeText();
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/style)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/style)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/style)

## See also

- [Using dynamic styling information](Web-API-CSS_Object_Model-Using_dynamic_styling_information--60678c4eba.md)
- [SVGElement.style](Web-API-SVGElement-style--22a561b6a9.md)
- [MathMLElement.style](Web-API-MathMLElement-style--a7861ad903.md)
- [HTMLElement.attributeStyleMap](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/attributeStyleMap)
- HTML [`style`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/style) attribute
