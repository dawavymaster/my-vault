---
title: 'MDN — HTMLMetaElement: content property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMetaElement/content
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 17f55e3ecb71257b0c0d406a33dc3c48e7d2a9914fdac98cce1545cd370f3cd1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 150
---

# MDN — HTMLMetaElement: content property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [What's in the head? Web page metadata](../learn_web_development/Learn_web_development-Core-Structuring_content-Webpage_metadata--974c723f31.md) · [HTMLMetaElement: name property](Web-API-HTMLMetaElement-name--f3175cfe1e.md) · [`<meta>` HTML metadata element](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) · [`<meta name>` HTML attribute](../web-html/Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMetaElement/content) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmetaelement/content/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmetaelement/content/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLMetaElement.content`

## Reference text

The **`HTMLMetaElement.content`** property gets or sets the `content` attribute of pragma directives and named [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) data in conjunction with [HTMLMetaElement.name](Web-API-HTMLMetaElement-name--f3175cfe1e.md) or [HTMLMetaElement.httpEquiv](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMetaElement/httpEquiv).
For more information, see the [content](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) attribute.

## Value

A string.

## Examples

### Reading meta element content

The following example queries a `<meta>` element that contains a `name` attribute with the value of `keywords`.
The `content` value is logged to the console to display the [keywords](../web-html/Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md) of the document:

```js
// given <meta name="keywords" content="documentation, HTML, web">
const meta = document.querySelector("meta[name='keywords']");
console.log(meta.content);
// "documentation, HTML, web"
```

### Creating a meta element with content

The following example creates a new `<meta>` element with a `name` attribute set to [`description`](../web-html/Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md).
The `content` attribute sets a description of the document and is appended to the document `<head>`:

```js
const meta = document.createElement("meta");
meta.name = "description";
meta.content =
  "The <meta> element can be used to provide document metadata in terms of name-value pairs, with the name attribute giving the metadata name, and the content attribute giving the value.";
document.head.appendChild(meta);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMetaElement/content)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMetaElement/content)

## See also

- [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md)
- [HTMLMetaElement.name](Web-API-HTMLMetaElement-name--f3175cfe1e.md)
- [HTMLMetaElement.httpEquiv](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMetaElement/httpEquiv)
- [Learn: Metadata in HTML](../learn_web_development/Learn_web_development-Core-Structuring_content-Webpage_metadata--974c723f31.md)
