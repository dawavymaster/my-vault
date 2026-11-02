---
title: 'MDN — HTMLMetaElement: name property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMetaElement/name
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cb357e535d1c702213a455b8afb6904158a4659ff2d71cfbdcefcbe5a6274fd4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 156
---

# MDN — HTMLMetaElement: name property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMetaElement: content property](Web-API-HTMLMetaElement-content--e14f8dc623.md) · [`<meta>` HTML metadata element](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) · [`<meta name>` HTML attribute](../web-html/Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMetaElement/name) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmetaelement/name/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmetaelement/name/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLMetaElement.name`

## Reference text

The **`HTMLMetaElement.name`** property is used in combination with [HTMLMetaElement.content](Web-API-HTMLMetaElement-content--e14f8dc623.md) to define the name-value pairs for the metadata of a document.
The `name` attribute defines the metadata name and the `content` attribute defines the value.

## Value

A string.

## Examples

### Reading the metadata name of a meta element

The following example queries the first `<meta>` element in a document.
The `name` value is logged to the console, showing that [keywords](../web-html/Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md) have been specified for the document:

```js
// given <meta name="keywords" content="documentation, HTML, web technologies">
const meta = document.querySelector("meta");
console.log(meta.name);
// "keywords"
```

### Creating a meta element with `author` metadata

The following example creates a new `<meta>` element with a `name` attribute set to [`author`](../web-html/Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md).
The `content` attribute sets the author of the document and the element is appended to the document `<head>`:

```js
let meta = document.createElement("meta");
meta.name = "author";
meta.content = "Franz Kafka";
document.head.appendChild(meta);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMetaElement/name)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMetaElement/name)

## See also

- [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md)
- [Possible values for the name attribute](../web-html/Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md)
