---
title: 'MDN — DOMParser: parseFromString() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMParser/parseFromString
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d3ac96a424324ceb58f0da436a16ec4519b9d17035d73b2a51b615f25aa96567
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1074
---

# MDN — DOMParser: parseFromString() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [SVG](../glossary/Glossary-SVG--c3ad06a176.md) · [DOMParser](Web-API-DOMParser--0f73b0f75a.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: parseHTMLUnsafe() static method](Web-API-Document-parseHTMLUnsafe_static--cd8e2932e8.md) · [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMParser/parseFromString) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domparser/parsefromstring/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domparser/parsefromstring/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DOMParser.parseFromString`

## Reference text

> [!WARNING]
> This method parses its input as HTML, writing the result into the DOM.
> APIs like this are known as [injection sinks](Web-API-Trusted_Types_API--9ff0a779ed.md), and are potentially a vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks, if the input originally came from an attacker.
>
> You can mitigate this risk by always passing `TrustedHTML` objects instead of strings and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md).
> See [Security considerations](#security_considerations) for more information.

The **`parseFromString()`** method of the [DOMParser](Web-API-DOMParser--0f73b0f75a.md) interface parses an input containing either HTML or XML, returning a [Document](Web-API-Document--50ea3a2869.md) with the type given in the [contentType](https://developer.mozilla.org/en-US/docs/Web/API/Document/contentType) property.

> [!NOTE]
> The [`Document.parseHTMLUnsafe()`](Web-API-Document-parseHTMLUnsafe_static--cd8e2932e8.md) static method provides an ergonomic alternative for parsing HTML markup into a [Document](Web-API-Document--50ea3a2869.md).

## Syntax

```js-nolint
parseFromString(input, mimeType)
```

### Parameters

- `input`
  - : A [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) instance or a string defining HTML to be parsed.
    The markup must contain either an [HTML](../glossary/Glossary-HTML--e5274ed210.md), [XML](https://developer.mozilla.org/en-US/docs/Glossary/XML), [XHTML](https://developer.mozilla.org/en-US/docs/Glossary/XHTML), or [SVG](../glossary/Glossary-SVG--c3ad06a176.md) document.
- `mimeType`
  - : A string that specifies whether the XML parser or the HTML parser is used to parse the string.

    Allowed values are:
    - `text/html`
    - `text/xml`
    - `application/xml`
    - `application/xhtml+xml`
    - `image/svg+xml`

### Return value

A [Document](Web-API-Document--50ea3a2869.md) with [contentType](https://developer.mozilla.org/en-US/docs/Web/API/Document/contentType) matching the given `mimeType`.

> [!NOTE]
> The browser may actually return an [HTMLDocument](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDocument) or [XMLDocument](https://developer.mozilla.org/en-US/docs/Web/API/XMLDocument) object.
> These derive from [Document](Web-API-Document--50ea3a2869.md) and add no attributes: they are essentially equivalent.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : This is thrown when:
    - `mimeType` is passed a value that is not one of the [allowed values](#mimetype).
    - `input` is passed a string value when [Trusted Types](Web-API-Trusted_Types_API--9ff0a779ed.md) are [enforced by a CSP](Web-API-Trusted_Types_API--9ff0a779ed.md) and no default policy is defined.

## Description

The **`parseFromString()`** method parses an input containing either HTML or XML, returning a [Document](Web-API-Document--50ea3a2869.md) with the [contentType](https://developer.mozilla.org/en-US/docs/Web/API/Document/contentType) matching the `mimeType`.
This `Document` contains a complete in-memory DOM that is separate from the main document in the associated page.

If the `mimeType` is `text/html` the input is parsed as HTML and [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements are marked as non-executable, events are not fired, and event handlers aren't called to run inline scripts.
While the document can download resources specified in [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) and [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) elements, it is essentially inert.
This is useful because you can parse HTML inputs that include [declarative shadow roots](https://developer.mozilla.org/en-US/docs/Glossary/Shadow%20tree), and perform operations on the document without affecting the visible page.
For example, you can use this to sanitize the input tree, and inject parts of the input into the visible DOM when needed.

For the other allowed values (`text/xml`, `application/xml`, `application/xhtml+xml`, and `image/svg+xml`) the input is parsed as XML.
This is useful if you want to import XML files, validate their structure, and extract data.
If the input doesn't represent well-formed XML, the returned document will contain a `<parsererror>` node describing the nature of the parsing error.

Disallowed `mimeType` values cause a [`TypeError`](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) to be thrown.

### Security considerations

This method parses its input into a separate in-memory DOM, disabling any [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements and stopping event handlers from running.
While the returned document is effectively inert, event handlers and scripts in its DOM will be able to run if they are inserted into the visible DOM.
The method is therefore a possible vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks, where potentially unsafe input is first parsed into a `Document` without being sanitized, and then injected into the visible/active DOM where code is able to run.

You should mitigate this risk by always passing [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) objects instead of strings, and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md) using the [`require-trusted-types-for`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-require-truste--fc23fc9aef.md) CSP directive.
This ensures that the input is passed through a transformation function, which has the chance to [sanitize](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) the input to remove potentially dangerous markup (such as [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements and event handler attributes), before it is injected.

Using `TrustedHTML` makes it possible to audit and check that sanitization code is effective in just a few places, rather than scattered across all your injection sinks.
You should not need to pass a sanitizer to the method when using `TrustedHTML`.

Note that even if you sanitize the input of elements and attributes that can execute code, you still need to be careful when taking any user input.
For example, your page might use data in an XML document to fetch files that it then executes.

## Examples

### Parsing an input using Trusted Types

In this example we'll safely parse a potentially harmful HTML input and then inject it into the DOM of the visible page.

To mitigate the risk of XSS, we'll create a `TrustedHTML` object from the string containing the HTML.
Trusted types are not yet supported on all browsers, so first we define the [trusted types tinyfill](Web-API-Trusted_Types_API--9ff0a779ed.md).
This acts as a transparent replacement for the trusted types JavaScript API:

```js
if (typeof trustedTypes === "undefined")
  trustedTypes = { createPolicy: (n, rules) => rules };
```

Next we create a [TrustedTypePolicy](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy) that defines a [createHTML()](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy/createHTML) for transforming an input string into [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) instances.
Commonly, implementations of `createHTML()` use a library such as [DOMPurify](https://github.com/cure53/DOMPurify) to sanitize the input, as shown below:

```js
const policy = trustedTypes.createPolicy("my-policy", {
  createHTML: (input) => DOMPurify.sanitize(input),
});
```

Then we use this `policy` object to create a `TrustedHTML` object from the potentially unsafe input string and parse it into a `Document`.
Note that the resulting `Document` will represent a complete HTML document with a root `<html>`, `<head>` and `<body>`, even though the input does not have these elements:

```js
// The potentially malicious string
const untrustedString = "<p>I might be XSS</p><img src='x' onerror='alert(1)'>";

// Create a TrustedHTML instance using the policy
const trustedHTML = policy.createHTML(untrustedString);

// Parse the TrustedHTML (which contains a trusted string)
const safeDocument = parser.parseFromString(trustedHTML, "text/html");
```

The `safeDocument` now contains a DOM that is sanitized of harmful elements according to our policy.
Below we use [Element.replaceWith()](https://developer.mozilla.org/en-US/docs/Web/API/Element/replaceWith) to replace the `body` of the visible DOM with the body of our document: scripts in the new body will run, as will code when event handlers are triggered.

```js
document.body.replaceWith(safeDocument.body);
```

### Parsing XML, SVG, and HTML

The code below shows how you use the method to parse each of the content types.
While you should use trusted types in real code, here they are omitted for brevity.

```js
const parser = new DOMParser();

const xmlString = "<warning>Beware of the tiger</warning>";
const doc1 = parser.parseFromString(xmlString, "application/xml");
console.log(doc1.contentType); // "application/xml"

const svgString = '<circle cx="50" cy="50" r="50"/>';
const doc2 = parser.parseFromString(svgString, "image/svg+xml");
console.log(doc2.contentType); // "image/svg+xml"

const htmlString = "<strong>Beware of the leopard</strong>";
const doc3 = parser.parseFromString(htmlString, "text/html");
console.log(doc3.contentType); // "text/html"

console.log(doc1.documentElement.textContent);
// "Beware of the tiger"

console.log(doc2.firstChild.tagName);
// "circle"

console.log(doc3.body.firstChild.textContent);
// "Beware of the leopard"
```

Note that the `application/xml` and `image/svg+xml` MIME types above are functionally identical — the latter does not include any SVG-specific parsing rules.

### Error handling

When using the XML parser with a string that doesn't represent well-formed XML, the [XMLDocument](https://developer.mozilla.org/en-US/docs/Web/API/XMLDocument) returned by `parseFromString` will contain a `<parsererror>` node describing the nature of the parsing error.

```js
const parser = new DOMParser();

const xmlString = "<warning>Beware of the missing closing tag";
const doc = parser.parseFromString(xmlString, "application/xml");
const errorNode = doc.querySelector("parsererror");
if (errorNode) {
  // parsing failed
} else {
  // parsing succeeded
}
```

Additionally, the parsing error may be reported to the browser's JavaScript console.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMParser/parseFromString)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMParser/parseFromString)

## See also

- [XMLSerializer](Web-API-XMLSerializer--bed5291999.md)
- [JSON.parse()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-parse--c41aac6af9.md) - counterpart for [JSON](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON--75bab3eb88.md) documents.
