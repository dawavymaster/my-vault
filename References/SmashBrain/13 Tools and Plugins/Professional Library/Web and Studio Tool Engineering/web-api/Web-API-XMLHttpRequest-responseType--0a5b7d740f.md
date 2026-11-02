---
title: 'MDN — XMLHttpRequest: responseType property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/responseType
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5427803e500f8865bd47b1822908963734ec57b00e64fbe99772aa54b45bc286
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 358
---

# MDN — XMLHttpRequest: responseType property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [Blob](Web-API-Blob--ebae84163e.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [Worker](Web-API-Worker--631c914a06.md) · [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/responseType) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/responsetype/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/responsetype/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XMLHttpRequest.responseType`

## Reference text

*[worker availability: see upstream page]*

The [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) property
**`responseType`** is an enumerated string value specifying
the type of data contained in the response.

It also lets the author change the
response type. If an empty string is set as the value of `responseType`, the
default value of `text` is used.

## Value

A string which specifies what type of data the response contains.
It can take the following values:

- `""`
  - : An empty `responseType` string is the same as `"text"`, the default type.
- `"arraybuffer"`
  - : The [response](Web-API-XMLHttpRequest-response--22db6a9413.md) is a JavaScript [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) containing binary data.
- `"blob"`
  - : The `response` is a [Blob](Web-API-Blob--ebae84163e.md) object containing the binary data.
- `"document"`
  - : The `response` is an [HTML](../glossary/Glossary-HTML--e5274ed210.md) [Document](Web-API-Document--50ea3a2869.md) or [XML](https://developer.mozilla.org/en-US/docs/Glossary/XML) [XMLDocument](https://developer.mozilla.org/en-US/docs/Web/API/XMLDocument), as appropriate based on the MIME type of the received data. See [HTML in XMLHttpRequest](Web-API-XMLHttpRequest_API-HTML_in_XMLHttpRequest--be25712f72.md) to learn more about using XHR to fetch HTML content.
- `"json"`
  - : The `response` is a JavaScript object created by parsing the contents of received data as [JSON](https://developer.mozilla.org/en-US/docs/Glossary/JSON).
- `"text"`
  - : The `response` is a text in a string.

> [!NOTE]
> When setting `responseType` to a particular value, the author should make
> sure that the server is actually sending a response compatible with that format. If
> the server returns data that is not compatible with the `responseType` that
> was set, the value of [response](Web-API-XMLHttpRequest-response--22db6a9413.md) will be
> `null`.

### Exceptions

- `InvalidAccessError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : An attempt was made to change the value of `responseType` on
    an `XMLHttpRequest` which is in synchronous mode but not in a
    [Worker](Web-API-Worker--631c914a06.md). For additional details, see [Synchronous XHR restrictions](#synchronous_xhr_restrictions) below.

## Usage notes

### Synchronous XHR restrictions

You cannot change the value of `responseType` in a synchronous
`XMLHttpRequest` except when the request belongs to a [Worker](Web-API-Worker--631c914a06.md).
This restriction is designed in part to help ensure that synchronous operations aren't
used for large transactions that block the browser's main thread, thereby bogging down
the user experience.

XHR requests are asynchronous by default; they are only placed in
synchronous mode by passing `false` as the value of the optional
`async` parameter when calling [open()](Web-API-XMLHttpRequest-open--b9a270df80.md).

### Restrictions in Workers

Attempts to set the value of `responseType` to `document` are
ignored in a [Worker](Web-API-Worker--631c914a06.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/responseType)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/responseType)

## See also

- [Using XMLHttpRequest](Web-API-XMLHttpRequest_API-Using_XMLHttpRequest--69c00fe26a.md)
- [HTML in XMLHttpRequest](Web-API-XMLHttpRequest_API-HTML_in_XMLHttpRequest--be25712f72.md)
- The response data: [response](Web-API-XMLHttpRequest-response--22db6a9413.md),
  [responseText](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/responseText), and
  [responseXML](Web-API-XMLHttpRequest-responseXML--b1fdfa4daf.md)
