---
title: MDN — HTMLMetaElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMetaElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 559aac9725c48c21efea834d26db5bf9e6db00e6e5a37fd7bc303c0661b08eac
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 282
---

# MDN — HTMLMetaElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLMetaElement: content property](Web-API-HTMLMetaElement-content--e14f8dc623.md) · [HTMLMetaElement: media property](Web-API-HTMLMetaElement-media--e08dc2ccb8.md) · [HTMLMetaElement: name property](Web-API-HTMLMetaElement-name--f3175cfe1e.md) · [`<meta>` HTML metadata element](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) · [`<meta name>` HTML attribute](../web-html/Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMetaElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmetaelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmetaelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLMetaElement`

## Reference text

The **`HTMLMetaElement`** interface contains descriptive metadata about a document provided in HTML as [`<meta>`](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) elements.
This interface inherits all of the properties and methods described in the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMetaElement)

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLMetaElement.content](Web-API-HTMLMetaElement-content--e14f8dc623.md)
  - : The 'value' part of the name-value pairs of the document metadata.
- [HTMLMetaElement.httpEquiv](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMetaElement/httpEquiv)
  - : The name of the pragma directive, the HTTP response header, for a document.
- [HTMLMetaElement.media](Web-API-HTMLMetaElement-media--e08dc2ccb8.md)
  - : The media context for a `theme-color` metadata property.
- [HTMLMetaElement.name](Web-API-HTMLMetaElement-name--f3175cfe1e.md)
  - : The 'name' part of the name-value pairs defining the named metadata of a document.
- [HTMLMetaElement.scheme](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMetaElement/scheme) *[deprecated]*
  - : Defines the scheme of the value in the [HTMLMetaElement.content](Web-API-HTMLMetaElement-content--e14f8dc623.md) attribute.
    This is deprecated and should not be used on new web pages.

## Instance methods

_No specific method; inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

## Examples

The following two examples show a general approach to using the `HTMLMetaElement` interface.
For specific examples, see the pages for the individual properties as described in the [Instance properties](#instance_properties) section above.

### Setting the page description metadata

The following example creates a new `<meta>` element with a `name` attribute set to [`description`](../web-html/Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md).
The `content` attribute sets a description of the document and is appended to the document `<head>`:

```js
const meta = document.createElement("meta");
meta.name = "description";
meta.content =
  "The <meta> element can be used to provide document metadata in terms of name-value pairs, with the name attribute giving the metadata name, and the content attribute giving the value.";
document.head.appendChild(meta);
```

### Setting the viewport metadata

The following example shows how to create a new `<meta>` element with a `name` attribute set to [`viewport`](../web-html/Web-HTML-Reference-Elements-meta-name-viewport--2d351790ea.md).
The `content` attribute sets the viewport size and is appended to the document `<head>`:

```js
const meta = document.createElement("meta");
meta.name = "viewport";
meta.content = "width=device-width";
document.head.appendChild(meta);
```

For more information on setting the viewport, see [`<meta name="viewport">`](../web-html/Web-HTML-Reference-Elements-meta-name-viewport--2d351790ea.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMetaElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMetaElement)

## See also

- The HTML element implementing this interface: [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md)
