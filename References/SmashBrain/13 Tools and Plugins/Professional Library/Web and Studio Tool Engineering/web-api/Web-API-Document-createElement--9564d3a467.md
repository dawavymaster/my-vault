---
title: 'MDN — Document: createElement() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/createElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 34decec1fcb8048865b8184ee0a03a2276d0809800664a2b4d0cc6dc7aeb9332
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 477
---

# MDN — Document: createElement() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) · [CustomElementRegistry: define() method](Web-API-CustomElementRegistry-define--0106b8e4eb.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: createElementNS() method](Web-API-Document-createElementNS--231977e422.md) · [Element](Web-API-Element--269bf6482f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/createElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/createelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/createelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.createElement`

## Reference text

The **`createElement()`** method of the [Document](Web-API-Document--50ea3a2869.md) interface creates a new [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) that has the specified `localName`.

If `localName` isn't recognized, the method creates an [HTMLUnknownElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLUnknownElement).

## Syntax

```js-nolint
createElement(localName)
createElement(localName, options)
```

### Parameters

- `localName`
  - : A string that specifies the type of element to be created.
    Don't use qualified names (like "html:a") with this method.
    When called on an HTML document, `createElement()` converts `localName` to lowercase before creating the element.
    In Firefox, Opera, and Chrome, `createElement(null)` works like `createElement("null")`.
- `options` *[optional]*
  - : An object with the following optional properties (note that only one of `is` and `customElementRegistry` may be set):
    - `is` *[optional]*
      - : A string defining the tag name for a custom element previously defined using [customElements.define()](Web-API-CustomElementRegistry-define--0106b8e4eb.md).
        The new element will be given an `is` attribute whose value is the custom element's tag name.
        See [Web component example](#web_component_example) for more details.
    - `customElementRegistry` *[optional]*
      - : A [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) that sets the [Scoped custom element registry](Web-API-Web_components-Using_custom_elements--210be53cd4.md) of a custom element.

### Return value

The new [Element](Web-API-Element--269bf6482f.md).

> [!NOTE]
> A new [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) is returned if the document is an [HTMLDocument](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDocument), which is the most common case.
> Otherwise a new [Element](Web-API-Element--269bf6482f.md) is returned.

### Exceptions

- `InvalidCharacterError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [`localName`](#localname) value is not a valid element name.
    A string is a valid element name if its length is at least 1 and:
    - it starts with an alphabet character and does not contain ASCII whitespace, `NULL`, `/`, or `>` (U+0000, U+002F, or U+003E, respectively).
    - it starts with `:` (U+003A), `_` (U+005F), or any characters in the range U+0080 to U+10FFFF (inclusive), _and_ the remaining code points only include those same characters along with the ASCII alphanumeric characters, `-` (U+002D), and `.` (U+002E),

    > [!NOTE]
    > Earlier versions of the specification were more restrictive, requiring that the `localName` be a valid [XML name](https://www.w3.org/TR/xml/#dt-name).

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if both the [`is`](#is) and [`customElementRegistry`](#customelementregistry) options are specified.

## Examples

### Basic example

This creates a new `<div>` and inserts it before the element with the ID `div1`.

#### HTML

```html
<!doctype html>
<html lang="en-US">
  <head>
    <meta charset="UTF-8" />
    <title>Working with elements</title>
  </head>
  <body>
    <div id="div1">The text above has been created dynamically.</div>
  </body>
</html>
```

#### JavaScript

```js
function addElement() {
  // create a new div element
  const newDiv = document.createElement("div");

  // and give it some content
  const newContent = document.createTextNode("Hi there and greetings!");

  // add the text node to the newly created div
  newDiv.appendChild(newContent);

  // add the newly created element and its content into the DOM
  const currentDiv = document.getElementById("div1");
  document.body.insertBefore(newDiv, currentDiv);
}

addElement();
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/createElement)

### Web component example

> [!NOTE]
> Check the [browser compatibility](#browser_compatibility) section for support, and the [`is`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/is) attribute reference for caveats on implementation reality of customized built-in elements.

The following example snippet is taken from our [expanding-list-web-component](https://github.com/mdn/web-components-examples/tree/main/expanding-list-web-component) example ([see it live also](https://mdn.github.io/web-components-examples/expanding-list-web-component/)). In this case, our custom element extends the [HTMLUListElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLUListElement), which represents the [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) element.

```js
// Create a class for the element
class ExpandingList extends HTMLUListElement {
  constructor() {
    // Always call super first in constructor
    super();

    // constructor definition left out for brevity
    // …
  }
}

// Define the new element
customElements.define("expanding-list", ExpandingList, { extends: "ul" });
```

If we wanted to create an instance of this element programmatically, we'd use a call along the following lines:

```js
let expandingList = document.createElement("ul", { is: "expanding-list" });
```

The new element will be given an [`is`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/is) attribute whose value is the custom element's tag name.

> [!NOTE]
> For backwards compatibility, some browsers will allow you to pass a string here instead of an object, where the string's value is the custom element's tag name.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/createElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/createElement)

## See also

- [Node.removeChild()](Web-API-Node-removeChild--aabdaded22.md)
- [Node.replaceChild()](Web-API-Node-replaceChild--9fb0169ee0.md)
- [Node.appendChild()](Web-API-Node-appendChild--4f942c0924.md)
- [Node.insertBefore()](Web-API-Node-insertBefore--2ad499840a.md)
- [Node.hasChildNodes()](https://developer.mozilla.org/en-US/docs/Web/API/Node/hasChildNodes)
- [document.createElementNS()](Web-API-Document-createElementNS--231977e422.md) — to explicitly specify the namespace URI for the element.
