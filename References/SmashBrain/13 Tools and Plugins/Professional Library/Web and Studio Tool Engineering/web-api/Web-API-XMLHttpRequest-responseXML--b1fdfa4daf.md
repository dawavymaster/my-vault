---
title: 'MDN — XMLHttpRequest: responseXML property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/responseXML
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fdfe3cd88e5f3130319ac9446971798813cdef763372ff77b593d8c0e67753e7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 210
---

# MDN — XMLHttpRequest: responseXML property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DOMParser](Web-API-DOMParser--0f73b0f75a.md) · [Document](Web-API-Document--50ea3a2869.md) · [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) · [XMLHttpRequest: overrideMimeType() method](Web-API-XMLHttpRequest-overrideMimeType--9019a19f73.md) · [XMLHttpRequest: response property](Web-API-XMLHttpRequest-response--22db6a9413.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/responseXML) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/responsexml/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/responsexml/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XMLHttpRequest.responseXML`

## Reference text

*[worker availability: see upstream page]*

The **`XMLHttpRequest.responseXML`** read-only property returns
a [Document](Web-API-Document--50ea3a2869.md) containing the HTML or XML retrieved by the request; or
`null` if the request was unsuccessful, has not yet been sent, or if the data
can't be parsed as XML or HTML.

> [!NOTE]
> The name `responseXML` is an artifact of this
> property's history; it works for both HTML and XML.

Usually, the response is parsed as `"text/xml"`. If the
[responseType](Web-API-XMLHttpRequest-responseType--0a5b7d740f.md) is set to
`"document"` and the request was made asynchronously, instead the response is
parsed as `"text/html"`. `responseXML` is `null` for
any other types of data, as well as for [`data:` URLs](../web-uri/Web-URI-Reference-Schemes-data--70936cbe8a.md).

If the server doesn't specify the [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) as
`"text/xml"` or `"application/xml"`, you can use
[XMLHttpRequest.overrideMimeType()](Web-API-XMLHttpRequest-overrideMimeType--9019a19f73.md) to parse it as XML anyway.

This property isn't available to workers.

## Value

A [Document](Web-API-Document--50ea3a2869.md) from parsing the XML or HTML received using
[XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md), or `null` if no data was received or if the
data is not XML/HTML.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [responseType](Web-API-XMLHttpRequest-responseType--0a5b7d740f.md) isn't either
    `document` or an empty string.

## Examples

```js
const xhr = new XMLHttpRequest();
xhr.open("GET", "/server");

// If specified, responseType must be empty string or "document"
xhr.responseType = "document";

// Force the response to be parsed as XML
xhr.overrideMimeType("text/xml");

xhr.onload = () => {
  if (xhr.readyState === xhr.DONE && xhr.status === 200) {
    console.log(xhr.response, xhr.responseXML);
  }
};

xhr.send();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/responseXML)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/responseXML)

## See also

- [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md)
- [XMLHttpRequest.response](Web-API-XMLHttpRequest-response--22db6a9413.md)
- [XMLHttpRequest.responseType](Web-API-XMLHttpRequest-responseType--0a5b7d740f.md)
- [Parsing and serializing XML](../web-xml/Web-XML-Guides-Parsing_and_serializing_XML--cc0cd4a0df.md)
- Parsing XML into a DOM tree: [DOMParser](Web-API-DOMParser--0f73b0f75a.md)
- Serializing a DOM tree into XML: [XMLSerializer](Web-API-XMLSerializer--bed5291999.md) (specifically, the
  [serializeToString()](Web-API-XMLSerializer-serializeToString--b2836acb92.md) method)
