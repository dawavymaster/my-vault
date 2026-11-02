---
title: 'MDN — XMLHttpRequest: readyState property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/readyState
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ea9c4f72e27c9e1b26b06c619d6b214df21ae23b02f2c5876923d8dafe24de1f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 212
---

# MDN — XMLHttpRequest: readyState property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) · [XMLHttpRequest: responseType property](Web-API-XMLHttpRequest-responseType--0a5b7d740f.md) · [XMLHttpRequest: send() method](Web-API-XMLHttpRequest-send--52f4080449.md) · [XMLHttpRequest: setRequestHeader() method](Web-API-XMLHttpRequest-setRequestHeader--ce32961a15.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/readyState) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/readystate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/readystate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XMLHttpRequest.readyState`

## Reference text

*[worker availability: see upstream page]*

The **`readyState`** read-only property of the [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) interface returns the state an XMLHttpRequest client is in. An XHR client exists in one of the following states:

| Value | State              | Description                                                     |
| ----- | ------------------ | --------------------------------------------------------------- |
| `0`   | `UNSENT`           | Client has been created. `open()` not called yet.               |
| `1`   | `OPENED`           | `open()` has been called.                                       |
| `2`   | `HEADERS_RECEIVED` | `send()` has been called, and headers and status are available. |
| `3`   | `LOADING`          | Downloading; `responseText` holds partial data.                 |
| `4`   | `DONE`             | The operation is complete.                                      |

- UNSENT
  - : The XMLHttpRequest client has been created, but the open() method hasn't been called yet.
- OPENED
  - : open() method has been invoked. During this state, the request headers can be set using the [setRequestHeader()](Web-API-XMLHttpRequest-setRequestHeader--ce32961a15.md) method and the [send()](Web-API-XMLHttpRequest-send--52f4080449.md) method can be called which will initiate the fetch.
- HEADERS_RECEIVED
  - : send() has been called, all redirects (if any) have been followed and the response headers have been received.
- LOADING
  - : Response's body is being received. If [`responseType`](Web-API-XMLHttpRequest-responseType--0a5b7d740f.md) is "text" or empty string, [`responseText`](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/responseText) will have the partial text response as it loads.
- DONE
  - : The fetch operation is complete. This could mean that either the data transfer has been completed successfully or failed.

## Example

```js
const xhr = new XMLHttpRequest();
console.log("UNSENT", xhr.readyState); // readyState will be 0

xhr.open("GET", "/api", true);
console.log("OPENED", xhr.readyState); // readyState will be 1

xhr.onprogress = () => {
  console.log("LOADING", xhr.readyState); // readyState will be 3
};

xhr.onload = () => {
  console.log("DONE", xhr.readyState); // readyState will be 4
};

xhr.send(null);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/readyState)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/readyState)
