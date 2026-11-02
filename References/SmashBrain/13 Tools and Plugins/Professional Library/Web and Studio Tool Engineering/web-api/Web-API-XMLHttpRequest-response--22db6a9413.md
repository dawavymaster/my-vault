---
title: 'MDN — XMLHttpRequest: response property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/response
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dec4a7b03582ad8b9adb2340ec4d7983e19ca583e48ae8434cd4bc508c5d4c39
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 209
---

# MDN — XMLHttpRequest: response property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [Document](Web-API-Document--50ea3a2869.md) · [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) · [XMLHttpRequest: open() method](Web-API-XMLHttpRequest-open--b9a270df80.md) · [XMLHttpRequest: readyState property](Web-API-XMLHttpRequest-readyState--af44db7795.md) · [XMLHttpRequest: responseType property](Web-API-XMLHttpRequest-responseType--0a5b7d740f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/response) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/response/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/response/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XMLHttpRequest.response`

## Reference text

*[worker availability: see upstream page]*

The **`response`** read-only property of the [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) interface returns the response's body content as an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [Blob](Web-API-Blob--ebae84163e.md), a [Document](Web-API-Document--50ea3a2869.md), a JavaScript [Object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md), or a string, depending on the value of the request's [responseType](Web-API-XMLHttpRequest-responseType--0a5b7d740f.md) property.

## Value

An appropriate object based on the value of [responseType](Web-API-XMLHttpRequest-responseType--0a5b7d740f.md).
You may attempt to request the data be provided in a specific format
by setting the value of `responseType` after calling
[open()](Web-API-XMLHttpRequest-open--b9a270df80.md) to initialize the request but before
calling [send()](Web-API-XMLHttpRequest-send--52f4080449.md) to send the request to the server.

The value is `null` if the request is not yet complete or was unsuccessful,
with the exception that when reading text data using a `responseType` of
`"text"` or the empty string (`""`), the response can contain the
response so far while the request is still in the `LOADING`
[readyState](Web-API-XMLHttpRequest-readyState--af44db7795.md) (3).

## Examples

This example presents a function, `load()`, which loads and processes a page
from the server. It works by creating an [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) object and
creating a listener for [readystatechange](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/readystatechange_event) events such that when
`readyState` changes to `DONE` (4), the `response` is
obtained and passed into the callback function provided to `load()`.

The content is handled as raw text data (since nothing here is overriding the default
[responseType](Web-API-XMLHttpRequest-responseType--0a5b7d740f.md)).

```js
const url = "somePage.html"; // A local page

function load(url, callback) {
  const xhr = new XMLHttpRequest();

  xhr.onreadystatechange = () => {
    if (xhr.readyState === 4) {
      callback(xhr.response);
    }
  };

  xhr.open("GET", url, true);
  xhr.send("");
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/response)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/response)

## See also

- [Using XMLHttpRequest](Web-API-XMLHttpRequest_API-Using_XMLHttpRequest--69c00fe26a.md)
- Getting text and HTML/XML data: [XMLHttpRequest.responseText](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/responseText) and
  [XMLHttpRequest.responseXML](Web-API-XMLHttpRequest-responseXML--b1fdfa4daf.md)
