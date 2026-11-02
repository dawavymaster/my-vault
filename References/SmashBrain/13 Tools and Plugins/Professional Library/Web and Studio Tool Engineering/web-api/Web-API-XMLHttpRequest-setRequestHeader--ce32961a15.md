---
title: 'MDN — XMLHttpRequest: setRequestHeader() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/setRequestHeader
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ed643b966911dfa913a644e176dd563e023f5a4d9836a87bf491ecd2575f9e8f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 252
---

# MDN — XMLHttpRequest: setRequestHeader() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Forbidden request header](../glossary/Glossary-Forbidden_request_header--cdc8dec4b4.md) · [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) · [XMLHttpRequest: open() method](Web-API-XMLHttpRequest-open--b9a270df80.md) · [XMLHttpRequest: send() method](Web-API-XMLHttpRequest-send--52f4080449.md) · [HTML in XMLHttpRequest](Web-API-XMLHttpRequest_API-HTML_in_XMLHttpRequest--be25712f72.md) · [Using XMLHttpRequest](Web-API-XMLHttpRequest_API-Using_XMLHttpRequest--69c00fe26a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/setRequestHeader) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/setrequestheader/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/setrequestheader/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XMLHttpRequest.setRequestHeader`

## Reference text

*[worker availability: see upstream page]*

The [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) method **`setRequestHeader()`** sets the value of an HTTP request header.
When using `setRequestHeader()`, you must call it after calling [open()](Web-API-XMLHttpRequest-open--b9a270df80.md), but before calling [send()](Web-API-XMLHttpRequest-send--52f4080449.md).
If this method is called several times with the same header, the values are merged into one single request header.

Each time you call `setRequestHeader()` after the first time you call it, the specified text is appended to the end of the existing header's content.

If no [Accept](../web-http/Web-HTTP-Reference-Headers-Accept--9b35a58863.md) header has been set using this, an `Accept` header with the type `"*/*"` is sent with the request when [send()](Web-API-XMLHttpRequest-send--52f4080449.md) is called.

For security reasons, there are several [forbidden request headers](../glossary/Glossary-Forbidden_request_header--cdc8dec4b4.md) whose values are controlled by the user agent. Any attempt to set a value for one of those headers from frontend JavaScript code will be ignored without warning or error.

In addition, the [`Authorization`](../web-http/Web-HTTP-Reference-Headers-Authorization--9c85a2a5e5.md) HTTP header may be added to a request, but will be removed if the request is redirected cross-origin.

> [!NOTE]
> For your custom fields, you may encounter a "**not allowed by Access-Control-Allow-Headers in preflight response**" exception when you send requests across domains.
> In this situation, you need to set up the [Access-Control-Allow-Headers](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Headers--a9125fc65f.md) in your response header at server side.

## Syntax

```js-nolint
setRequestHeader(header, value)
```

### Parameters

- `header`
  - : The name of the header whose value is to be set.
- `value`
  - : The value to set as the body of the header.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/setRequestHeader)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/setRequestHeader)

## See also

- [Using XMLHttpRequest](Web-API-XMLHttpRequest_API-Using_XMLHttpRequest--69c00fe26a.md)
- [HTML in XMLHttpRequest](Web-API-XMLHttpRequest_API-HTML_in_XMLHttpRequest--be25712f72.md)
