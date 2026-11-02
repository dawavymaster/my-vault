---
title: 'MDN — Element: getAttribute() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/getAttribute
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 66c9bfc610aa6e5ea59d22e756f9f68943f99e5a972b4224449cc078a22efa76
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 288
---

# MDN — Element: getAttribute() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Character reference](../glossary/Glossary-Character_reference--494a58fb46.md) · [Attr](Web-API-Attr--cccf5b5864.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: getAttributeNode() method](Web-API-Element-getAttributeNode--0acca8810c.md) · [Element: innerHTML property](Web-API-Element-innerHTML--b180a10802.md) · [Element: setAttribute() method](Web-API-Element-setAttribute--94bc409c95.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/getAttribute) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/getattribute/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/getattribute/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.getAttribute`

## Reference text

The **`getAttribute()`** method of the [Element](Web-API-Element--269bf6482f.md) interface returns the string value of the specified attribute of the specified element. It returns `null` if the element doesn't have an attribute with the given name.

If you need to inspect the [Attr](Web-API-Attr--cccf5b5864.md) node's properties, you can use the [getAttributeNode()](Web-API-Element-getAttributeNode--0acca8810c.md) method instead.

## Syntax

```js-nolint
getAttribute(attrName)
```

### Parameters

- `attrName`
  - : A string specifying the name of the attribute. When called on an HTML element in a DOM flagged as an HTML document, the name is normalized to lowercase.

### Return value

A string containing the attribute's value, or `null` if the element doesn't have an attribute with the given name.

## Usage notes

### Decoded character references in attribute values

HTML [character references](../glossary/Glossary-Character_reference--494a58fb46.md) in an attribute's source markup (for example, `&lt;`, `&amp;`, or `&#x3C;`) are decoded by the HTML parser when the document is parsed, so `getAttribute()` returns the decoded value, not the original source.

Given:

```html
<div id="example" data-payload="&lt;b&gt;hi&lt;/b&gt;"></div>
```

calling `document.getElementById("example").getAttribute("data-payload")` returns the string `"<b>hi</b>"`.

Treating the return value from `getAttribute()` as already-escaped HTML is unsafe. If you read an attribute that holds untrusted data and then assign it to [innerHTML](Web-API-Element-innerHTML--b180a10802.md) or insert it into the document as markup, any HTML references used to escape special characters will already be decoded, and the result can be exploited for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md).

Use [textContent](Web-API-Node-textContent--bc984df7ef.md) (or another text-safe API) for untrusted data instead of `innerHTML`.

### Retrieving nonce values

For security reasons, [CSP](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) nonces from non-script sources, such as CSS selectors and `.getAttribute("nonce")` calls, are hidden.

```js example-bad
const nonce = script.getAttribute("nonce");
// returns empty string
```

Instead of retrieving the nonce from the content attribute, use the
[nonce](Web-API-HTMLElement-nonce--2eac389153.md) property:

```js
const nonce = script.nonce;
```

## Examples

```html
<!-- example div in an HTML DOC -->
<div id="div1">Hi Champ!</div>
```

```js
const div1 = document.getElementById("div1");
// <div id="div1">Hi Champ!</div>

const exampleAttr = div1.getAttribute("id");
// "div1"

const lang = div1.getAttribute("lang");
// null
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/getAttribute)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/getAttribute)

## See also

- [Element.hasAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/Element/hasAttribute)
- [Element.setAttribute()](Web-API-Element-setAttribute--94bc409c95.md)
- [Element.removeAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/Element/removeAttribute)
- [Element.toggleAttribute()](Web-API-Element-toggleAttribute--94266d15b0.md)
