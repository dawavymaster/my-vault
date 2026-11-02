---
title: 'MDN — Element: outerHTML property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/outerHTML
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b3b6c5ed0664f34cba6ba478151631416e358c10451075408b435c83b6351330
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 964
---

# MDN — Element: outerHTML property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DOMParser](Web-API-DOMParser--0f73b0f75a.md) · [Document](Web-API-Document--50ea3a2869.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: getHTML() method](Web-API-Element-getHTML--e715cb0078.md) · [Element: innerHTML property](Web-API-Element-innerHTML--b180a10802.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/outerHTML) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/outerhtml/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/outerhtml/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.outerHTML`

## Reference text

> [!WARNING]
> This property parses its input as HTML, writing the result into the DOM.
> APIs like this are known as [injection sinks](Web-API-Trusted_Types_API--9ff0a779ed.md), and are potentially a vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks, if the input originally came from an attacker.
>
> You can mitigate this risk by always assigning `TrustedHTML` objects instead of strings and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md).
> See [Security considerations](#security_considerations) for more information.

The **`outerHTML`** attribute of the [Element](Web-API-Element--269bf6482f.md) interface gets or sets the HTML or XML markup of the element and its descendants, omitting any [shadow roots](https://developer.mozilla.org/en-US/docs/Glossary/shadow%20tree) in both cases.

To get or set the contents of an element, use the [innerHTML](Web-API-Element-innerHTML--b180a10802.md) property instead.

## Value

Getting the property returns a string containing an HTML serialization of the `element` and its descendants.

Setting the property accepts either a [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) object or a string.
The input is parsed as HTML and replaces the element and all its descendants with the result.
When set to the `null` value, that `null` value is converted to the empty string (`""`), so `element.outerHTML = null` is equivalent to `element.outerHTML = ""`.

### Exceptions

- `NoModificationAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if an attempt was made to set `outerHTML` on an element which is a direct child of a [Document](Web-API-Document--50ea3a2869.md), such as [Document.documentElement](https://developer.mozilla.org/en-US/docs/Web/API/Document/documentElement).
- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if an attempt was made to set `outerHTML` using an XML input which is not well-formed.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the property is set to a string when [Trusted Types](Web-API-Trusted_Types_API--9ff0a779ed.md) are [enforced by a CSP](Web-API-Trusted_Types_API--9ff0a779ed.md) and no default policy is defined.

## Description

`outerHTML` gets a serialization of the element, or sets HTML or XML that should be parsed to replace it within the element's parent.

If the element has no parent node, setting its `outerHTML` property will not change it or its descendants.
For example:

```js
const div = document.createElement("div");
div.outerHTML = '<div class="test">test</div>';
console.log(div.outerHTML); // output: "<div></div>"
```

Also, while the element will be replaced in the document, the variable whose `outerHTML` property was set will still hold a reference to the original element:

```js
const p = document.querySelector("p");
console.log(p.nodeName); // shows: "P"
p.outerHTML = "<div>This div replaced a paragraph.</div>";
console.log(p.nodeName); // still "P";
```

### Escaped attribute values

The returned value will escape some values in HTML attributes.
Here we see that the `&` character is escaped:

```js
const anchor = document.createElement("a");
anchor.href = "https://developer.mozilla.org?a=b&c=d";
console.log(anchor.outerHTML); // output: "<a href='https://developer.mozilla.org?a=b&amp;c=d'></a>"
```

Some browsers also serialize the `<` and `>` characters as `&lt;` and `&gt;` when they appear in attribute values (see [Browser compatibility](#browser_compatibility)).
This is to prevent a potential security vulnerability ([mutation XSS](https://securitum.com/mutation-xss-via-mathml-mutation-dompurify-2-0-17-bypass.html)) in which an attacker can craft input that bypasses a [sanitization function](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md), enabling a cross-site scripting (XSS) attack.

### Shadow DOM considerations

The serialization of the DOM tree read from the property does not include [shadow roots](https://developer.mozilla.org/en-US/docs/Glossary/shadow%20tree).
If you want to get an HTML serialization of an element that includes shadow roots, you must instead use the [Element.getHTML()](Web-API-Element-getHTML--e715cb0078.md) method.
Note that this gets the _contents_ of the element.

Similarly, when setting element content using `outerHTML`, the HTML input is parsed into DOM elements that do not contain shadow roots.
So for example [`<template>`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) is parsed into as [HTMLTemplateElement](Web-API-HTMLTemplateElement--b44ba541ea.md), whether or not the [`shadowrootmode`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) attribute is specified.
If you want to set an element's _contents_ from an HTML input that includes declarative shadow roots, you must instead use [Element.setHTMLUnsafe()](Web-API-Element-setHTMLUnsafe--50ffd99126.md) or [ShadowRoot.setHTMLUnsafe()](Web-API-ShadowRoot-setHTMLUnsafe--5a52dfe43c.md).

### Security considerations

The `outerHTML` property is possible vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks, as it can be used to inject potentially unsafe strings provided by a user into the DOM.
While the property does prevent [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements from executing when they are injected, it is susceptible to many other ways that attackers can craft HTML to run malicious JavaScript.
For example, the following example would execute the code in the `error` event handler, because the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) `src` value is not a valid image URL:

```js
const name = "<img src='x' onerror='alert(1)'>";
element.outerHTML = name; // shows the alert
```

You can mitigate these issues by always assigning [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) objects instead of strings, and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md) using the [`require-trusted-types-for`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-require-truste--fc23fc9aef.md) CSP directive.
This ensures that the input is passed through a transformation function, which has the chance to [sanitize](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) the input to remove potentially dangerous markup before it is injected.

## Examples

### Getting the serialization of an element

Reading `outerHTML` causes the user agent to serialize the element.

Given the following HTML:

```html
<div id="example">
  <p>Content</p>
  <p>Further Elaborated</p>
</div>
```

You can get and log the markup for the [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) as shown:

```js
const myElement = document.querySelector("#example");
const contents = myElement.outerHTML;
console.log(contents);
// '<div id="example">\n  <p>Content</p>\n  <p>Further Elaborated</p>\n</div>'
```

### Replacing the element

In this example we'll replace an element in the DOM by assigning HTML to the element's `outerHTML` property.
To mitigate the risk of XSS, we'll first create a `TrustedHTML` object from the string containing the HTML, and then assign that object to `outerHTML`.

Trusted types are not yet supported on all browsers, so first we define the [trusted types tinyfill](Web-API-Trusted_Types_API--9ff0a779ed.md).
This acts as a transparent replacement for the Trusted Types JavaScript API:

```js
if (typeof trustedTypes === "undefined")
  trustedTypes = { createPolicy: (n, rules) => rules };
```

Next we create a [TrustedTypePolicy](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy) that defines a [createHTML()](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy/createHTML) for transforming an input string into [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) instances.
Commonly implementations of `createHTML()` use a library such as [DOMPurify](https://github.com/cure53/DOMPurify) to sanitize the input as shown below:

```js
const policy = trustedTypes.createPolicy("my-policy", {
  createHTML: (input) => DOMPurify.sanitize(input),
});
```

Then we use this `policy` object to create a `TrustedHTML` object from the potentially unsafe input string, and assign the result to the element:

```js
// The potentially malicious string
const untrustedString = "<p>I might be XSS</p><img src='x' onerror='alert(1)'>";

// Create a TrustedHTML instance using the policy
const trustedHTML = policy.createHTML(untrustedString);

// Inject the TrustedHTML (which contains a trusted string)
const element = document.querySelector("#container");
element.outerHTML = trustedHTML; // Replaces the element with id "container"

// Note that the  #container div is no longer part of the document tree,
```

> [!WARNING]
> While you can directly assign a string to `outerHTML` this is a [security risk](#security_considerations) if the string to be inserted might contain potentially malicious content.
> You should use `TrustedHTML` to ensure that the content is sanitized before it is inserted, and you should set a CSP header to [enforce trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/outerHTML)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/outerHTML)

## See also

- Serializing DOM trees into XML strings: [XMLSerializer](Web-API-XMLSerializer--bed5291999.md)
- Parsing XML or HTML into DOM trees: [DOMParser](Web-API-DOMParser--0f73b0f75a.md)
- [HTMLElement.outerText](Web-API-HTMLElement-outerText--84baa70075.md)
