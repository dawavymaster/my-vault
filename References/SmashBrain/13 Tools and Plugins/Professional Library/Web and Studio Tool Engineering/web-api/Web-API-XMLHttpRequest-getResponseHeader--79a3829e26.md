---
title: 'MDN — XMLHttpRequest: getResponseHeader() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/getResponseHeader
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f3ea64b89aa1b95de0f15b711d0a0028daec0611731b29eacfaaa7e87a511652
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 223
---

# MDN — XMLHttpRequest: getResponseHeader() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) · [XMLHttpRequest: getAllResponseHeaders() method](Web-API-XMLHttpRequest-getAllResponseHeaders--9aae280bc6.md) · [XMLHttpRequest: readyState property](Web-API-XMLHttpRequest-readyState--af44db7795.md) · [XMLHttpRequest: response property](Web-API-XMLHttpRequest-response--22db6a9413.md) · [XMLHttpRequest: setRequestHeader() method](Web-API-XMLHttpRequest-setRequestHeader--ce32961a15.md) · [Using XMLHttpRequest](Web-API-XMLHttpRequest_API-Using_XMLHttpRequest--69c00fe26a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/getResponseHeader) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/getresponseheader/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/getresponseheader/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XMLHttpRequest.getResponseHeader`

## Reference text

*[worker availability: see upstream page]*

The [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) method
**`getResponseHeader()`** returns the string containing the
text of a particular header's value.

If there are multiple response headers
with the same name, then their values are returned as a single concatenated string,
where each value is separated from the previous one by a pair of comma and space. The
`getResponseHeader()` method returns the value as a UTF byte sequence.

> [!NOTE]
> The search for the header name is case-insensitive.

If you need to get the raw string of all of the headers, use the
[getAllResponseHeaders()](Web-API-XMLHttpRequest-getAllResponseHeaders--9aae280bc6.md) method,
which returns the entire raw header string.

## Syntax

```js-nolint
getResponseHeader(headerName)
```

### Parameters

- `headerName`
  - : A string indicating the name of the header you want to return the
    text value of.

### Return value

A string representing the header's text value, or `null`
if either the response has not yet been received or the header doesn't exist in the
response.

## Examples

In this example, a request is created and sent, and a [readystatechange](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/readystatechange_event)
handler is established to look for the [readyState](Web-API-XMLHttpRequest-readyState--af44db7795.md)
to indicate that the headers have been received; when that is the case,
the value of the [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header is fetched. If the
`Content-Type` isn't the desired value, the [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) is
canceled by calling [abort()](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/abort).

```js
const client = new XMLHttpRequest();
client.open("GET", "unicorns-are-awesome.txt", true);
client.send();

client.onreadystatechange = () => {
  if (client.readyState === client.HEADERS_RECEIVED) {
    const contentType = client.getResponseHeader("Content-Type");
    if (contentType !== myExpectedType) {
      client.abort();
    }
  }
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/getResponseHeader)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/getResponseHeader)

## See also

- [Using XMLHttpRequest](Web-API-XMLHttpRequest_API-Using_XMLHttpRequest--69c00fe26a.md)
- [HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md)
- [getAllResponseHeaders()](Web-API-XMLHttpRequest-getAllResponseHeaders--9aae280bc6.md)
- [response](Web-API-XMLHttpRequest-response--22db6a9413.md)
- Setting request headers: [setRequestHeader()](Web-API-XMLHttpRequest-setRequestHeader--ce32961a15.md)
