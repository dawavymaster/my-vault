---
title: 'MDN — Element: querySelector() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/querySelector
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b95927e90274f80ec56befa33bcba7dfbff5989c92a568dfa072b7498b56f373
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 623
---

# MDN — Element: querySelector() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Attribute_selectors--58386821bc.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document: querySelector() method](Web-API-Document-querySelector--9e4e04059a.md) · [Document: querySelectorAll() method](Web-API-Document-querySelectorAll--02146c012d.md) · [DocumentFragment: querySelector() method](Web-API-DocumentFragment-querySelector--00dad8d065.md) · [Selection and traversal on the DOM tree](Web-API-Document_Object_Model-Selection_and_traversal_on_the_DOM_--d7b79360e4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/querySelector) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/queryselector/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/queryselector/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.querySelector`

## Reference text

The **`querySelector()`** method of the [Element](Web-API-Element--269bf6482f.md)
interface returns the first element that is a descendant of the element on which it is
invoked that matches the specified group of selectors.

## Syntax

```js-nolint
querySelector(selectors)
```

### Parameters

- `selectors`
  - : A string containing one or more selectors to match. This string
    must be a valid CSS selector string; if it isn't, a `SyntaxError` exception
    is thrown.

    Note that the HTML specification does not require attribute values to be valid CSS identifiers. If a [`class`](../web-html/Web-HTML-Reference-Global_attributes-class--f803e7f4f8.md) or [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute value is not a valid CSS identifier, then you must escape it before using it in a selector, either by calling [CSS.escape()](https://developer.mozilla.org/en-US/docs/Web/API/CSS/escape_static) on the value, or using one of the techniques described in [Escaping characters](../web-css/Web-CSS-Reference-Values-ident--c6a2a30b4d.md). See [Escaping attribute values](#escaping_attribute_values) for an example.

### Return value

The first descendant element of `baseElement` which matches the specified
group of `selectors`. The entire hierarchy of elements is considered when
matching, including those outside the set of elements including `baseElement`
and its descendants; in other words, `selectors` is first applied to the
whole document, not the `baseElement`, to generate an initial list of
potential elements. The resulting elements are then examined to see if they are
descendants of `baseElement`. The first match of those remaining elements is
returned by the `querySelector()` method.

If no matches are found, the returned value is `null`.

### Exceptions

- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the specified `selectors` are invalid.

## Examples

Let's consider a few examples.

### Find a specific element with specific values of an attribute

In this first example, the first [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) element which either has no
type or has type "text/css" in the HTML document body is returned:

```js
const el = document.body.querySelector(
  "style[type='text/css'], style:not([type])",
);
```

### Get direct descendants using the :scope pseudo-class

This example uses the [:scope](../web-css/Web-CSS-Reference-Selectors--scope--3142de7e72.md) pseudo-class to retrieve direct children of the `parentElement` element.

#### HTML

```html
<div>
  <h6>Page Title</h6>
  <div id="parent">
    <span>Love is Kind.</span>
    <span>
      <span>Love is Patient.</span>
    </span>
    <span>
      <span>Love is Selfless.</span>
    </span>
  </div>
</div>
```

#### CSS

```css
span {
  display: block;
  margin-bottom: 5px;
}
.red span {
  background-color: red;
  padding: 5px;
}
```

#### JavaScript

```js
const parentElement = document.querySelector("#parent");
let allChildren = parentElement.querySelectorAll(":scope > span");
allChildren.forEach((item) => item.classList.add("red"));
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/querySelector)

### The entire hierarchy counts

This example demonstrates that the hierarchy of the entire document is considered when
applying `selectors`, so that levels outside the specified
`baseElement` are still considered when locating matches.

#### HTML

```html
<div>
  <h5>Original content</h5>
  <p>
    inside paragraph
    <span>inside span</span>
    inside paragraph
  </p>
</div>
<div>
  <h5>Output</h5>
  <div id="output"></div>
</div>
```

#### JavaScript

```js
const baseElement = document.querySelector("p");
document.getElementById("output").textContent =
  baseElement.querySelector("div span").textContent;
```

#### Result

The result looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/querySelector)

Notice how the `"div span"` selector still successfully matches the
[span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) element, even though the `baseElement`'s child nodes
do not include the [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element (it is still part of the specified
selector).

### Escaping attribute values

This example shows that if an HTML document contains an [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) which is not a valid [CSS identifier](../web-css/Web-CSS-Reference-Values-ident--c6a2a30b4d.md), then we must escape the attribute value before using it in `querySelector()`.

#### HTML

In the following code, a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element has an `id` of `"this?element"`, which is not a valid CSS identifier, because the `"?"` character is not allowed in CSS identifiers.

We also have three buttons, and a [pre](../web-html/Web-HTML-Reference-Elements-pre--104b655c5c.md) element for logging errors.

```html
<div id="container">
  <div id="this?element"></div>
</div>

<button id="no-escape">No escape</button>
<button id="css-escape">CSS.escape()</button>
<button id="manual-escape">Manual escape</button>

<pre id="log"></pre>
```

#### CSS

```css
div {
  background-color: blue;
  margin: 1rem 0;
  height: 100px;
  width: 200px;
}
```

#### JavaScript

All three buttons, when clicked, try to select the `<div>`, and then set its background color to a random value.

- The first button uses the `"this?element"` value directly.
- The second button escapes the value using [CSS.escape()](https://developer.mozilla.org/en-US/docs/Web/API/CSS/escape_static).
- The third button explicitly escapes the `"?"` character using a backslash. Note that we must also escape the backslash itself, using another backslash, like: `"\\?"`.

```js
const container = document.querySelector("#container");
const log = document.querySelector("#log");

function random(number) {
  return Math.floor(Math.random() * number);
}

function setBackgroundColor(id) {
  log.textContent = "";

  try {
    const element = container.querySelector(`#${id}`);
    const randomColor = `rgb(${random(255)} ${random(255)} ${random(255)})`;
    element.style.backgroundColor = randomColor;
  } catch (e) {
    log.textContent = e;
  }
}

document.querySelector("#no-escape").addEventListener("click", () => {
  setBackgroundColor("this?element");
});

document.querySelector("#css-escape").addEventListener("click", () => {
  setBackgroundColor(CSS.escape("this?element"));
});

document.querySelector("#manual-escape").addEventListener("click", () => {
  setBackgroundColor("this\\?element");
});
```

#### Result

Clicking the first button gives an error, while the second and third buttons work properly.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/querySelector)

### More examples

See [Document.querySelector()](Web-API-Document-querySelector--9e4e04059a.md) for additional examples of the proper
format for the `selectors`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/querySelector)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/querySelector)

## See also

- [Selection and traversal on the DOM tree](Web-API-Document_Object_Model-Selection_and_traversal_on_the_DOM_--d7b79360e4.md)
- [Attribute selectors](../web-css/Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md) in the CSS
  Guide
- [Attribute selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Attribute_selectors--58386821bc.md) in the MDN Learning Area
- [Element.querySelectorAll()](Web-API-Element-querySelectorAll--5eda510524.md)
- [Document.querySelector()](Web-API-Document-querySelector--9e4e04059a.md) and
  [Document.querySelectorAll()](Web-API-Document-querySelectorAll--02146c012d.md)
- [DocumentFragment.querySelector()](Web-API-DocumentFragment-querySelector--00dad8d065.md) and
  [DocumentFragment.querySelectorAll()](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/querySelectorAll)
- Other methods that take selectors: [element.closest()](Web-API-Element-closest--1bcde5569c.md) and
  [element.matches()](https://developer.mozilla.org/en-US/docs/Web/API/element/matches).
