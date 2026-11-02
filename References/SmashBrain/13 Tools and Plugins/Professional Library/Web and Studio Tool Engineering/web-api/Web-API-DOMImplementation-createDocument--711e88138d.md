---
title: 'MDN — DOMImplementation: createDocument() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMImplementation/createDocument
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9b99ec767188d8fc1b83536ce5860d0e93495faea6ca21404ff02453b57186bd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 334
---

# MDN — DOMImplementation: createDocument() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DocumentType](Web-API-DocumentType--ba83bc53a0.md) · [null](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMImplementation/createDocument) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domimplementation/createdocument/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domimplementation/createdocument/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DOMImplementation.createDocument`

## Reference text

The **`createDocument()`** method of the [DOMImplementation](https://developer.mozilla.org/en-US/docs/Web/API/DOMImplementation) interface creates and returns an [XMLDocument](https://developer.mozilla.org/en-US/docs/Web/API/XMLDocument).

## Syntax

```js-nolint
createDocument(namespaceURI, qualifiedName)
createDocument(namespaceURI, qualifiedName, documentType)
```

### Parameters

- `namespaceURI`
  - : A string containing the namespace URI of the document to be created, or `null` if the document doesn't belong to one.
- `qualifiedName`
  - : A string containing the qualified name of the document to be created.
    A [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md) value is treated the same as the empty string (`""`).

    The format of the qualified name is `prefix:localName` or `localName`, where the parts are defined as:
    - `prefix` *[optional]*
      - : A "short alias" for the namespace.
        The prefix is optional, but if it is specified the `namespaceURI` parameter must also be specified.
        If the prefix is set to `xml` or `xmlns`, the `namespaceURI` must be set to `http://www.w3.org/XML/1998/namespace` or `http://www.w3.org/2000/xmlns/`, respectively.
        Defaults to `null`.

    - `localName`
      - : The local name of the document.

- `documentType` *[optional]*
  - : The [DocumentType](Web-API-DocumentType--ba83bc53a0.md) of the document to be created. It defaults to `null`.

### Return value

The newly-created [XMLDocument](https://developer.mozilla.org/en-US/docs/Web/API/XMLDocument).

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

## Examples

### Basic usage

```js
const doc = document.implementation.createDocument(
  "http://www.w3.org/1999/xhtml",
  "html",
  null,
);
const body = document.createElementNS("http://www.w3.org/1999/xhtml", "body");
body.setAttribute("id", "abc");
doc.documentElement.appendChild(body);
alert(doc.getElementById("abc")); // [object HTMLBodyElement]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMImplementation/createDocument)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMImplementation/createDocument)

## See also

- The [DOMImplementation](https://developer.mozilla.org/en-US/docs/Web/API/DOMImplementation) interface it belongs to.
