---
title: 'MDN — XMLHttpRequest: getAllResponseHeaders() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/getAllResponseHeaders
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b4d5e4e74bb1fc396144d0f184c79c2dab67324c12aca5139a521006db94f875
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 232
---

# MDN — XMLHttpRequest: getAllResponseHeaders() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) · [XMLHttpRequest: setRequestHeader() method](Web-API-XMLHttpRequest-setRequestHeader--ce32961a15.md) · [Using XMLHttpRequest](Web-API-XMLHttpRequest_API-Using_XMLHttpRequest--69c00fe26a.md) · [Content-Type header](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/getAllResponseHeaders) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/getallresponseheaders/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/getallresponseheaders/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XMLHttpRequest.getAllResponseHeaders`

## Reference text

*[worker availability: see upstream page]*

The [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) method
**`getAllResponseHeaders()`** returns all the response
headers, separated by [CRLF](https://developer.mozilla.org/en-US/docs/Glossary/CRLF), as a string, or returns `null`
if no response has been received.

If a network error happened, an empty string
is returned.

> [!NOTE]
> For multipart requests, this returns the headers from the
> _current_ part of the request, not from the original channel.

## Syntax

```js-nolint
getAllResponseHeaders()
```

### Parameters

None.

### Return value

A string representing all of the response's headers (except those
whose field name is `Set-Cookie`) separated by [CRLF](https://developer.mozilla.org/en-US/docs/Glossary/CRLF),
or `null` if no response has been received. If a network error
happened, an empty string is returned.

An example of what a raw header string looks like:

```http
date: Fri, 08 Dec 2017 21:04:30 GMT\r\n
content-encoding: gzip\r\n
x-content-type-options: nosniff\r\n
server: meinheld/0.6.1\r\n
x-frame-options: DENY\r\n
content-type: text/html; charset=utf-8\r\n
connection: keep-alive\r\n
strict-transport-security: max-age=63072000\r\n
vary: Cookie, Accept-Encoding\r\n
content-length: 6502\r\n
x-xss-protection: 1; mode=block\r\n
```

Each line is terminated by both carriage return and line feed characters
(`\r\n`). These are essentially delimiters separating each of the headers.

> [!NOTE]
> In modern browsers, the header names are returned in all lower
> case, as per the latest spec.

## Examples

This example examines the headers in the request's [readystatechange](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/readystatechange_event) event. The code shows how to obtain
the raw header string, as well as how to convert it into an array of individual headers
and then how to take that array and create a mapping of header names to their values.

```js
const request = new XMLHttpRequest();
request.open("GET", "foo.txt", true);
request.send();

request.onreadystatechange = () => {
  if (request.readyState === request.HEADERS_RECEIVED) {
    // Get the raw header string
    const headers = request.getAllResponseHeaders();

    // Convert the header string into an array
    // of individual headers
    const arr = headers.trim().split(/[\r\n]+/);

    // Create a map of header names to values
    const headerMap = {};
    arr.forEach((line) => {
      const parts = line.split(": ");
      const header = parts.shift();
      const value = parts.join(": ");
      headerMap[header] = value;
    });
  }
};
```

Once this is done, you can, for example:

```js
const contentType = headerMap["content-type"];
```

This obtains the value of the [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header into the variable
`contentType`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/getAllResponseHeaders)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/getAllResponseHeaders)

## See also

- [Using XMLHttpRequest](Web-API-XMLHttpRequest_API-Using_XMLHttpRequest--69c00fe26a.md)
- Setting request headers: [setRequestHeader()](Web-API-XMLHttpRequest-setRequestHeader--ce32961a15.md)
