---
title: 'MDN — Element: querySelectorAll() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/querySelectorAll
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bac93edf6fc9cce0125664972a559613a832758e0925893fb173d9ed6173144a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 948
---

# MDN — Element: querySelectorAll() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Attribute_selectors--58386821bc.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document: querySelector() method](Web-API-Document-querySelector--9e4e04059a.md) · [Document: querySelectorAll() method](Web-API-Document-querySelectorAll--02146c012d.md) · [DocumentFragment: querySelector() method](Web-API-DocumentFragment-querySelector--00dad8d065.md) · [Selection and traversal on the DOM tree](Web-API-Document_Object_Model-Selection_and_traversal_on_the_DOM_--d7b79360e4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/querySelectorAll) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/queryselectorall/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/queryselectorall/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.querySelectorAll`

## Reference text

The [Element](Web-API-Element--269bf6482f.md) method **`querySelectorAll()`**
returns a static (not live) [NodeList](Web-API-NodeList--2c2c092e66.md) representing a list of elements
matching the specified group of selectors which are descendants of the element on which
the method was called.

## Syntax

```js-nolint
querySelectorAll(selectors)
```

### Parameters

- `selectors`
  - : A string containing one or more selectors to match. This string
    must be a valid CSS selector string; if it isn't, a `SyntaxError` exception
    is thrown.

    Note that the HTML specification does not require attribute values to be valid CSS identifiers. If a [`class`](../web-html/Web-HTML-Reference-Global_attributes-class--f803e7f4f8.md) or [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute value is not a valid CSS identifier, then you must escape it before using it in a selector, either by calling [CSS.escape()](https://developer.mozilla.org/en-US/docs/Web/API/CSS/escape_static) on the value, or using one of the techniques described in [Escaping characters](../web-css/Web-CSS-Reference-Values-ident--c6a2a30b4d.md). See [Escaping attribute values](#escaping_attribute_values) for an example.

    The selectors are applied to the entire document, not just the particular element on which `querySelectorAll()` is called. To restrict the selector to the element on which `querySelectorAll()` is called, include the [:scope](../web-css/Web-CSS-Reference-Selectors--scope--3142de7e72.md) pseudo-class at the start of the selector. See the [selector scope](#selector_scope) example.

### Return value

A non-live [NodeList](Web-API-NodeList--2c2c092e66.md) containing one [Element](Web-API-Element--269bf6482f.md) object for
each descendant node that matches at least one of the specified selectors. The elements are in document order — that is, parents before children, earlier siblings before later siblings.

> [!NOTE]
> If the specified `selectors` include a [CSS pseudo-element](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md), the returned list
> is always empty.

### Exceptions

- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the syntax of the specified `selectors` string is not valid.

## Examples

### Getting all elements with a custom data value

This example uses the [attribute selector](../web-css/Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md) to select multiple elements with a `data-name` data attribute that contains "funnel-chart-percent".

```html
<section class="box" id="sect1">
  <div data-name="funnel-chart-percent1">10.900%</div>
  <div data-name="funnel-chart-percent2">3700.00%</div>
  <div data-name="funnel-chart-percent3">0.00%</div>
</section>
```

```js
const refs = [
  ...document.querySelectorAll(`[data-name*="funnel-chart-percent"]`),
];
```

### Obtaining a list of matches

To obtain a [NodeList](Web-API-NodeList--2c2c092e66.md) of all of the [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) elements
contained within the element `myBox`:

```js
const matches = myBox.querySelectorAll("p");
```

This example returns a list of all [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements within
`myBox` with a class of either `note` or `alert`:

```js
const matches = myBox.querySelectorAll("div.note, div.alert");
```

Here, we get a list of the document's `<p>` elements whose immediate
parent element is a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) with the class `"highlighted"` and
which are located inside a container whose ID is `"test"`.

```js
const container = document.querySelector("#test");
const matches = container.querySelectorAll("div.highlighted > p");
```

This example uses an [attribute selector](../web-css/Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md) to return a list of the [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) elements in the document
that contain an attribute named `"data-src"`:

```js
const matches = document.querySelectorAll("iframe[data-src]");
```

Here, an attribute selector is used to return a list of the list items contained within
a list whose ID is `"user-list"` which have a `"data-active"`
attribute whose value is `"1"`:

```js
const container = document.querySelector("#user-list");
const matches = container.querySelectorAll("li[data-active='1']");
```

### Accessing the matches

Once the [NodeList](Web-API-NodeList--2c2c092e66.md) of matching elements is returned, you can examine it
just like any array. If the array is empty (that is, its `length` property is
`0`), then no matches were found.

Otherwise, you can use standard array notation to access the contents of the list. You
can use any common looping statement, such as:

```js
const highlightedItems = userList.querySelectorAll(".highlighted");

highlightedItems.forEach((userItem) => {
  deleteUser(userItem);
});
```

> [!NOTE]
> `NodeList` is not a genuine array, that is to say it doesn't
> have array methods like `slice`, `some`, `map`, etc. To convert it into an array, try
> `Array.from(nodeList)`.

### Selector scope

The `querySelectorAll()` method applies its selectors to the whole document: they are not scoped to the element on which the method is called. To scope the selectors, include the [:scope](../web-css/Web-CSS-Reference-Selectors--scope--3142de7e72.md) pseudo-class at the start of the selector string.

#### HTML

In this example the HTML contains:

- two buttons: `#select` and `#select-scope`
- three nested `<div>` elements: `#outer`, `#subject`, and `#inner`
- a `<pre>` element which the example uses for output.

```html
<button id="select">Select</button>
<button id="select-scope">Select with :scope</button>

<div id="outer">
  #outer
  <div id="subject">
    #subject
    <div id="inner">#inner</div>
  </div>
</div>

<pre id="output"></pre>
```

```css hidden
div {
  margin: 0.5rem;
  padding: 0.5rem;
  border: 3px lightseagreen solid;
  border-radius: 5px;
  font-family: monospace;
}

pre,
button {
  margin: 0.5rem;
  padding: 0.5rem;
}
```

#### JavaScript

In the JavaScript, we first select the `#subject` element.

When the `#select` button is pressed, we call `querySelectorAll()` on `#subject`, passing `"#outer #inner"` as the selector string.

When the `#select-scope` button is pressed, we again call `querySelectorAll()` on `#subject`, but this time we pass `":scope #outer #inner"` as the selector string.

```js
const subject = document.querySelector("#subject");

const select = document.querySelector("#select");
select.addEventListener("click", () => {
  const selected = subject.querySelectorAll("#outer #inner");
  output.textContent = `Selection count: ${selected.length}`;
});

const selectScope = document.querySelector("#select-scope");
selectScope.addEventListener("click", () => {
  const selected = subject.querySelectorAll(":scope #outer #inner");
  output.textContent = `Selection count: ${selected.length}`;
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/querySelectorAll)

When we press "Select", the selector selects all elements with an ID of `inner` that also have an ancestor with an ID of `outer`. Note that even though `#outer` is outside the `#subject` element, it is still used in selection, so our `#inner` element is found.

When we press "Select with :scope", the `:scope` pseudo-class restricts the selector scope to `#subject`, so `#outer` is not used in selector matching, and we don't find the `#inner` element.

### Escaping attribute values

This example shows that if an HTML document contains an [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) which is not a valid [CSS identifier](../web-css/Web-CSS-Reference-Values-ident--c6a2a30b4d.md), then we must escape the attribute value before using it in `querySelectorAll()`.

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
    const elements = container.querySelectorAll(`#${id}`);
    const randomColor = `rgb(${random(255)} ${random(255)} ${random(255)})`;
    elements[0].style.backgroundColor = randomColor;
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/querySelectorAll)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/querySelectorAll)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/querySelectorAll)

## See also

- [Selection and traversal on the DOM tree](Web-API-Document_Object_Model-Selection_and_traversal_on_the_DOM_--d7b79360e4.md)
- [Attribute selectors](../web-css/Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md) in the CSS
  Guide
- [Attribute selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Attribute_selectors--58386821bc.md) in the MDN Learning Area
- [Element.querySelector()](Web-API-Element-querySelector--c6f3d1849d.md)
- [Document.querySelector()](Web-API-Document-querySelector--9e4e04059a.md) and
  [Document.querySelectorAll()](Web-API-Document-querySelectorAll--02146c012d.md)
- [DocumentFragment.querySelector()](Web-API-DocumentFragment-querySelector--00dad8d065.md) and
  [DocumentFragment.querySelectorAll()](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/querySelectorAll)
