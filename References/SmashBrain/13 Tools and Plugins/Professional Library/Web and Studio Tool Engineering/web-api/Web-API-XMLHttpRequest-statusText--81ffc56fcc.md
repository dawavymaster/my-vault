---
title: 'MDN — XMLHttpRequest: statusText property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/statusText
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6adf91062b27894b260fb84f12a22d11f50b699a794c3bfc2979e8292d7955b0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 150
---

# MDN — XMLHttpRequest: statusText property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XMLHttpRequest: readyState property](Web-API-XMLHttpRequest-readyState--af44db7795.md) · [HTTP: Hypertext Transfer Protocol](../web-http/Web-HTTP--b32a60486b.md) · [HTTP response status codes](../web-http/Web-HTTP-Reference-Status--c471266999.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/statusText) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/statustext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/statustext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XMLHttpRequest.statusText`

## Reference text

*[worker availability: see upstream page]*

The read-only **`XMLHttpRequest.statusText`** property returns a string containing the response's status message as returned by the HTTP server. Unlike [`XMLHttpRequest.status`](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/status) which indicates a numerical status code, this property contains the _text_ of the response status, such as "OK" or "Not Found". If the request's [`readyState`](Web-API-XMLHttpRequest-readyState--af44db7795.md) is in `UNSENT` or `OPENED` state, the value of `statusText` will be an empty string.

If the server response doesn't explicitly specify a status text, `statusText` will assume the default value "OK".

> [!NOTE]
> Responses over an HTTP/2 connection will always have an empty string as status message as HTTP/2 does not support them.

## Value

A string.

## Examples

```js
const xhr = new XMLHttpRequest();
console.log("0 UNSENT", xhr.statusText);

xhr.open("GET", "/server", true);
console.log("1 OPENED", xhr.statusText);

xhr.onprogress = () => {
  console.log("3 LOADING", xhr.statusText);
};

xhr.onload = () => {
  console.log("4 DONE", xhr.statusText);
};

xhr.send(null);

/**
 * Outputs the following:
 *
 * 0 UNSENT
 * 1 OPENED
 * 3 LOADING OK
 * 4 DONE OK
 */
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/statusText)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/statusText)

## See also

- List of [HTTP status](../web-http/Web-HTTP-Reference-Status--c471266999.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
- [WHATWG Fetch Living Standard](https://fetch.spec.whatwg.org/#concept-response-status-message)
