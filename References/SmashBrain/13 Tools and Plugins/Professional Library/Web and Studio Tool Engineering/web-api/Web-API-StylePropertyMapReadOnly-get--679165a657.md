---
title: 'MDN — StylePropertyMapReadOnly: get() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly/get
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a5ecdf60c8d4ffa9db614e2031c17625f55d604f4e35f06449e6108b73b61fce
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 360
---

# MDN — StylePropertyMapReadOnly: get() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSKeywordValue](Web-API-CSSKeywordValue--bfc7ba42ad.md) · [CSSMathSum](Web-API-CSSMathSum--a00f97c593.md) · [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) · [Using the CSS Typed Object Model](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md) · [Element: computedStyleMap() method](Web-API-Element-computedStyleMap--6c8e23d983.md) · [StylePropertyMapReadOnly](Web-API-StylePropertyMapReadOnly--e04c2d4314.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly/get) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/stylepropertymapreadonly/get/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/stylepropertymapreadonly/get/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.StylePropertyMapReadOnly.get`

## Reference text

*[worker availability: see upstream page]*

The **`get()`** method of the [StylePropertyMapReadOnly](Web-API-StylePropertyMapReadOnly--e04c2d4314.md) interface returns a [CSSStyleValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue)-derived object for the first value of the specified property.

Use [getAll()](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly/getAll) to get all the values of a CSS property that can have multiple values, such as [background-image](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) or [transition](../web-css/Web-CSS-Reference-Properties-transition--5d723926a0.md).

## Syntax

```js-nolint
get(property)
```

### Parameters

- `property`
  - : The name of the property.
    Custom property names (starting with `--`) are matched case-sensitively; standard property names are not.

### Return value

A [CSSStyleValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue)-derived object, or [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) if `property` has no value in the map.

The concrete type of the returned object depends on the property and its value.
For example, a property assigned a keyword might return a [CSSKeywordValue](Web-API-CSSKeywordValue--bfc7ba42ad.md), while a property assigned the result of a mathematical operation might return a [CSSMathSum](Web-API-CSSMathSum--a00f97c593.md).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if `property` is not a valid CSS property name.

## Examples

### Basic usage

This example shows how to get a few properties and their values.

#### HTML

First we create a link inside a paragraph:

```html
<p>
  <a href="https://example.com">Link</a>
</p>
```

```html hidden
<pre id="log"></pre>
```

#### CSS

The CSS styles the `font-weight` of the paragraph, and defines and uses a custom property for the color of the link:

```css
p {
  font-weight: bold;
}
a {
  --color: red;
  color: var(--color);
}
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

First we call [`computedStyleMap()`](Web-API-Element-computedStyleMap--6c8e23d983.md) on the element to get its style map: a `StylePropertyMapReadOnly` object.
We create an array of properties of interest and use the `get()` method of `StylePropertyMapReadOnly` to log only those values.

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText += `${text}\n`;
}
```

```js
// get the element and its style map
const myElement = document.querySelector("a");
const styleMap = myElement.computedStyleMap();

// array of properties we're interested in
const properties = ["font-weight", "border-left-color", "color", "--color"];

// log the value of each property of interest
for (const property of properties) {
  log(`${property}: ${styleMap.get(property)}`);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly/get)

### Getting different value types

This example demonstrates that `get()` can return objects of different types, depending on the property and its value.

First it applies a number of different properties to an element using CSS.
It then reads them back via JavaScript and logs the constructor name and value of each property.
The logging code itself isn't part of the demonstration, so it's hidden here.

#### HTML

First we define an [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) with id `demoBox` to which we'll add styles.

```html
<div id="demoBox">Text</div>
```

```html hidden
<pre id="log"></pre>
```

#### CSS

```css
#demoBox {
  --my-custom-property: "some text";
  opacity: 0.5;
  width: calc(30% - 20px);
  display: block;
  transform: translate(10px, 10px);
}
```

```css hidden
#log {
  height: 330px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

Next we use [`computedStyleMap()`](Web-API-Element-computedStyleMap--6c8e23d983.md) to get the `StylePropertyMapReadOnly` object for the demo box, and iterate through each of the properties we added, logging their constructor name and value.

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText += `${text}\n`;
}
```

```js
const styleMap = document.querySelector("#demoBox").computedStyleMap();
const properties = [
  "opacity",
  "display",
  "width",
  "transform",
  "--my-custom-property",
];

for (const property of properties) {
  const value = styleMap.get(property);
  log(property);
  log(`  type: ${value.constructor.name}`);
  log(`  value: ${value}\n`);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly/get)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly/get)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly/get)

## See also

- [getAll()](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly/getAll)
- [has()](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMapReadOnly/has)
- [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md)
- [Learning Houdini: the CSS Typed Object Model](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md)
