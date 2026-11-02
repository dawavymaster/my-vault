---
title: 'MDN — Document: createElementNS() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/createElementNS
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 394c51aa7e312c396abce285df638630a5dbdfe32e0bf8e0c324c3d59b0fb6ca
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 574
---

# MDN — Document: createElementNS() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) · [CustomElementRegistry: define() method](Web-API-CustomElementRegistry-define--0106b8e4eb.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: createElement() method](Web-API-Document-createElement--9564d3a467.md) · [Element](Web-API-Element--269bf6482f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/createElementNS) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/createelementns/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/createelementns/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.createElementNS`

## Reference text

The **`createElementNS()`** method of the [Document](Web-API-Document--50ea3a2869.md) interface creates a new element with the specified namespace URI and qualified name.

This is useful in mixed-namespace documents, such as SVG or MathML embedded in HTML, where the parser cannot reliably infer the namespace.

The [createElement()](Web-API-Document-createElement--9564d3a467.md) method is simpler if you want to create a plain HTML element.

## Syntax

```js-nolint
createElementNS(namespaceURI, qualifiedName)
createElementNS(namespaceURI, qualifiedName, options)
```

### Parameters

- `namespaceURI`
  - : A string that specifies the [namespaceURI](Web-API-Element-namespaceURI--f5974ad9cb.md) to associate with the element. Some important namespace URIs are:
    - [HTML](../web-html/Web-HTML--861c0fcac6.md)
      - : `http://www.w3.org/1999/xhtml`
    - [SVG](../web-svg/Web-SVG--08f1599d21.md)
      - : `http://www.w3.org/2000/svg`
    - [MathML](../web-mathml/Web-MathML--414559e9bd.md)
      - : `http://www.w3.org/1998/Math/MathML`

- `qualifiedName`
  - : A string containing the qualified name of the new element.
    The [nodeName](https://developer.mozilla.org/en-US/docs/Web/API/node/nodeName) property of the created element is initialized with this value.

    The format of the qualified name is `prefix:localName` or `localName`, where the parts are defined as:
    - `prefix` *[optional]*
      - : A "short alias" for the namespace.
        The prefix is optional, but if it is specified the `namespaceURI` parameter must also be specified.
        If the prefix is set to `xml` or `xmlns`, the `namespaceURI` must be set to `http://www.w3.org/XML/1998/namespace` or `http://www.w3.org/2000/xmlns/`, respectively.

        The value is used to initialize the new element's [prefix](https://developer.mozilla.org/en-US/docs/Web/API/Element/prefix) property.
        Defaults to `null`.

    - `localName`
      - : The local name of the element.
        The value is used to initialize the new element's [localName](https://developer.mozilla.org/en-US/docs/Web/API/Element/localName) property.

- `options` *[optional]*
  - : An object with the following optional properties (note that only one of `is` and `customElementRegistry` may be set):
    - `is` *[optional]*
      - : A string defining the tag name for a custom element previously defined using [customElements.define()](Web-API-CustomElementRegistry-define--0106b8e4eb.md).
        The new element will be given an `is` attribute whose value is the custom element's tag name.
    - `customElementRegistry` *[optional]*
      - : A [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) that sets the [Scoped custom element registry](Web-API-Web_components-Using_custom_elements--210be53cd4.md) of a custom element.

    For backward compatibility, some browsers allow you to pass a string here instead of an object, where the string's value is the custom element's tag name.
    See [Extending native HTML elements](https://web.dev/articles/web-components) for more information on how to use this parameter.

### Return value

The new [Element](Web-API-Element--269bf6482f.md).

### Exceptions

- `NamespaceError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [`namespaceURI`](#namespaceuri) value is:
    - not a valid namespace URI.
    - set to the empty string when `prefix` has a value.
    - not the value `http://www.w3.org/XML/1998/namespace` or `http://www.w3.org/2000/xmlns/` when [`prefix`](#prefix) is set to `xml` or `xmlns`, respectively.
- `InvalidCharacterError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if either the `prefix` or `localName` is not valid:
    - The `prefix` must have at least one character, and cannot contain ASCII whitespace, `NULL`, `/`, or `>` (U+0000, U+002F, or U+003E, respectively).
    - The `localName` is a valid element name if it has a length of at least 1 and:
      - it starts with an alphabet character and does not contain ASCII whitespace, `NULL`, `/`, or `>` (U+0000, U+002F, or U+003E, respectively).
      - it starts with `:` (U+003A), `_` (U+005F), or any characters in the range U+0080 to U+10FFFF (inclusive), _and_ the remaining code points only include those same characters along with the ASCII alphanumeric characters, `-` (U+002D), and `.` (U+002E),

    > [!NOTE]
    > Earlier versions of the specification were more restrictive, requiring that the `qualifiedName` be a valid [XML name](https://www.w3.org/TR/xml/#dt-name).

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if both the [`is`](#is) and [`customElementRegistry`](#customelementregistry) options are specified.

## Examples

### Basic usage

This shows how to create a new `<div>` element in the [XHTML](https://developer.mozilla.org/en-US/docs/Glossary/XHTML) namespace.

```js
const divElementXHTML = document.createElementNS(
  "http://www.w3.org/1999/xhtml",
  "div",
);

// This is equivalent!
const divElementHTML = document.createElement("div");
```

### Create an SVG element

This example shows how you might create an SVG element ([SVGSVGElement](Web-API-SVGSVGElement--c7b0305e60.md)) and append it to the HTML `<body>` element.

Using `createElementNS()` with the SVG namespace is necessary when working with an HTML document.
If you were to call [createElement(\"svg\")](Web-API-Document-createElement--9564d3a467.md), an [HTMLUnknownElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLUnknownElement) would be returned, and the SVG would not be rendered.

```js
const svgNS = "http://www.w3.org/2000/svg";

const svg = document.createElementNS(svgNS, "svg");
svg.setAttribute("width", "100");
svg.setAttribute("height", "100");

const circle = document.createElementNS(svgNS, "circle");
circle.setAttribute("cx", "50");
circle.setAttribute("cy", "50");
circle.setAttribute("r", "40");
circle.setAttribute("fill", "steelblue");

svg.appendChild(circle);
document.body.appendChild(svg);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/createElementNS)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/createElementNS)

## See also

- [document.createElement()](Web-API-Document-createElement--9564d3a467.md)
- [document.createTextNode()](https://developer.mozilla.org/en-US/docs/Web/API/document/createTextNode)
- [Element.namespaceURI](Web-API-Element-namespaceURI--f5974ad9cb.md)
