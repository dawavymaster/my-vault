---
title: 'MDN — Document: querySelector() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelector
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d9cc8fefb8960f241065efc4dd05c739b2a211905ef639d21c4a7b56d1284f1a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 578
---

# MDN — Document: querySelector() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: querySelectorAll() method](Web-API-Document-querySelectorAll--02146c012d.md) · [Selection and traversal on the DOM tree](Web-API-Document_Object_Model-Selection_and_traversal_on_the_DOM_--d7b79360e4.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: querySelector() method](Web-API-Element-querySelector--c6f3d1849d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelector) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/queryselector/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/queryselector/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.querySelector`

## Reference text

The [Document](Web-API-Document--50ea3a2869.md) method **`querySelector()`**
returns the first [Element](Web-API-Element--269bf6482f.md) within the document that matches the specified
[CSS selector](../web-css/Web-CSS-Guides-Selectors--7e03e72fb3.md), or group of CSS selectors. If no matches are found, `null` is returned.

The matching is done using depth-first pre-order traversal of the document's nodes starting with the first element in the document's markup and iterating through sequential nodes by order of the number of child nodes.

If the specified selector matches an ID that is incorrectly used more than once in the
document, the first element with that ID is returned.

[CSS pseudo-elements](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) will never return any elements.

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

An [Element](Web-API-Element--269bf6482f.md) object representing the first element in the document
that matches the specified set of [CSS selectors](../web-css/Web-CSS-Guides-Selectors--7e03e72fb3.md), or `null` if there are no matches.

If you need a list of all elements matching the specified selectors, you should use
[querySelectorAll()](Web-API-Document-querySelectorAll--02146c012d.md) instead.

### Exceptions

- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the syntax of the specified _selectors_ is invalid.

## Examples

### Finding the first element matching a class

In this example, the first element in the document with the class
`myclass` is returned:

```js
const el = document.querySelector(".myclass");
```

### Complex selectors

Selectors can also be really powerful, as demonstrated in the following example. Here,
the first [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element with the name "login"
(`<input name="login"/>`) located inside a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) whose
class is "user-panel main" (`<div class="user-panel main">`) in the
document is returned:

```js
const el = document.querySelector("div.user-panel.main input[name='login']");
```

### Negation

As all CSS selector strings are valid, you can also negate selectors:

```js
const el = document.querySelector(
  "div.user-panel:not(.main) input[name='login']",
);
```

This will select an input with a parent div with the `user-panel` class but
not the `main` class.

### Escaping attribute values

This example shows that if an HTML document contains an [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) which is not a valid [CSS identifier](../web-css/Web-CSS-Reference-Values-ident--c6a2a30b4d.md), then we must escape the attribute value before using it in `querySelector()`.

#### HTML

In the following code, a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element has an `id` of `"this?element"`, which is not a valid CSS identifier, because the `"?"` character is not allowed in CSS identifiers.

We also have three buttons, and a [pre](../web-html/Web-HTML-Reference-Elements-pre--104b655c5c.md) element for logging errors.

```html
<div id="this?element"></div>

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
const log = document.querySelector("#log");

function random(number) {
  return Math.floor(Math.random() * number);
}

function setBackgroundColor(id) {
  log.textContent = "";

  try {
    const element = document.querySelector(`#${id}`);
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelector)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelector)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelector)

## See also

- [Selection and traversal on the DOM tree](Web-API-Document_Object_Model-Selection_and_traversal_on_the_DOM_--d7b79360e4.md)
- [Element.querySelector()](Web-API-Element-querySelector--c6f3d1849d.md)
- [Document.querySelectorAll()](Web-API-Document-querySelectorAll--02146c012d.md)
- [Element.querySelectorAll()](Web-API-Element-querySelectorAll--5eda510524.md)
