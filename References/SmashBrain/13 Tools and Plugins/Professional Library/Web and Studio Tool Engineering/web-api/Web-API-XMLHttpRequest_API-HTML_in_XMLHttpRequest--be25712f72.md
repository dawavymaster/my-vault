---
title: MDN — HTML in XMLHttpRequest
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API/HTML_in_XMLHttpRequest
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f344ee6c8f56031e26f4e18858860c993525dbdf4b818579da9d17dc41095272
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 268
---

# MDN — HTML in XMLHttpRequest

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) · [XMLHttpRequest: open() method](Web-API-XMLHttpRequest-open--b9a270df80.md) · [XMLHttpRequest: responseType property](Web-API-XMLHttpRequest-responseType--0a5b7d740f.md) · [XMLHttpRequest: responseXML property](Web-API-XMLHttpRequest-responseXML--b1fdfa4daf.md) · [XMLHttpRequest: send() method](Web-API-XMLHttpRequest-send--52f4080449.md) · [Using XMLHttpRequest](Web-API-XMLHttpRequest_API-Using_XMLHttpRequest--69c00fe26a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API/HTML_in_XMLHttpRequest) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest_api/html_in_xmlhttprequest/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest_api/html_in_xmlhttprequest/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- browser-compat: `api.XMLHttpRequest`

## Reference text

[MDN DefaultAPISidebar — XMLHttpRequest API](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API/HTML_in_XMLHttpRequest)

The W3C [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) specification adds [HTML](../web-html/Web-HTML--861c0fcac6.md) parsing support to [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md), which originally supported only [XML](https://developer.mozilla.org/en-US/docs/Glossary/XML) parsing. This feature allows Web apps to obtain an HTML resource as a parsed [DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM) using `XMLHttpRequest`.

To get an overview of how to use `XMLHttpRequest` in general, see [Using XMLHttpRequest](Web-API-XMLHttpRequest_API-Using_XMLHttpRequest--69c00fe26a.md).

## Limitations

To discourage the synchronous use of `XMLHttpRequest`, HTML support is not available in the synchronous mode. Also, HTML support is only available if the [responseType](Web-API-XMLHttpRequest-responseType--0a5b7d740f.md) property has been set to `"document"`. This limitation avoids wasting time parsing HTML uselessly when legacy code uses `XMLHttpRequest` in the default mode to retrieve [responseText](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/responseText) for `text/html` resources. Also, this limitation avoids problems with legacy code that assumes that [responseXML](Web-API-XMLHttpRequest-responseXML--b1fdfa4daf.md) is `null` for HTTP error pages (which often have a `text/html` response body).

## Usage

Retrieving an HTML resource as a DOM using [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) works just like retrieving an XML resource as a DOM using `XMLHttpRequest`, except you can't use the synchronous mode and you have to explicitly request a document by assigning the string `"document"` to the [responseType](Web-API-XMLHttpRequest-responseType--0a5b7d740f.md) property of the `XMLHttpRequest` object after calling [open()](Web-API-XMLHttpRequest-open--b9a270df80.md) but before calling [send()](Web-API-XMLHttpRequest-send--52f4080449.md).

```js
const xhr = new XMLHttpRequest();
xhr.onload = () => {
  console.log(xhr.responseXML.title);
};
xhr.open("GET", "file.html");
xhr.responseType = "document";
xhr.send();
```

## Character encoding

If the character encoding is declared in the HTTP [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header, that character encoding is used. Failing that, if there is a byte order mark, the encoding indicated by the byte order mark is used. Failing that, if there is a [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) element that declares the encoding within the first 1024 bytes of the file, that encoding is used. Otherwise, the file is decoded as UTF-8.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API/HTML_in_XMLHttpRequest)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API/HTML_in_XMLHttpRequest)

## See also

- [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md)
- [Using XMLHttpRequest](Web-API-XMLHttpRequest_API-Using_XMLHttpRequest--69c00fe26a.md)
