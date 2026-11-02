---
title: 'MDN — Response: text() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Response/text
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9a3f41cbddba1f5f937aa706252399ed174e63cccf3c4c2d79a14834e3aa43a8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 233
---

# MDN — Response: text() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Using the Fetch API](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md) · [HTMLElement: innerText property](Web-API-HTMLElement-innerText--7175173c90.md) · [Request: Request() constructor](Web-API-Request-Request--407a86aee6.md) · [Response](Web-API-Response--3be930f95e.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Response/text) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/text/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/text/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Response.text`

## Reference text

*[worker availability: see upstream page]*

The **`text()`** method of the [Response](Web-API-Response--3be930f95e.md) interface takes a [Response](Web-API-Response--3be930f95e.md) stream and reads it to completion.
It returns a promise that resolves with a [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md).
The response is _always_ decoded using UTF-8.

## Syntax

```js-nolint
text()
```

### Parameters

None.

### Return value

A Promise that resolves with a [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md).

### Exceptions

- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The request was [aborted](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md).
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown for one of the following reasons:
    - The response body is [disturbed or locked](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md).
    - There was an error decoding the body content (for example, because the [Content-Encoding](../web-http/Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md) header is incorrect).

## Examples

In our [fetch text example](https://github.com/mdn/dom-examples/tree/main/fetch/fetch-text) (run [fetch text live](https://mdn.github.io/dom-examples/fetch/fetch-text/)), we have an [article](../web-html/Web-HTML-Reference-Elements-article--4ec738c942.md) element and three links (stored in the `myLinks` array.)
First, we loop through all of these and give each one an `onclick` event handler so that the `getData()` function is run — with the link's `data-page` identifier passed to it as an argument — when one of the links is clicked.

When `getData()` is run, we create a new request using the [Request()](Web-API-Request-Request--407a86aee6.md) constructor, then use it to fetch a specific `.txt` file.
When the fetch is successful, we read a string out of the response using `text()`, then set the [innerText](Web-API-HTMLElement-innerText--7175173c90.md) of the [article](../web-html/Web-HTML-Reference-Elements-article--4ec738c942.md) element equal to the text object.

```js
const myArticle = document.querySelector("article");
const myLinks = document.querySelectorAll("ul a");

for (const link of myLinks) {
  link.onclick = (e) => {
    e.preventDefault();
    const linkData = e.target.getAttribute("data-page");
    getData(linkData);
  };
}

function getData(pageId) {
  console.log(pageId);
  const myRequest = new Request(`${pageId}.txt`);
  fetch(myRequest)
    .then((response) => {
      if (!response.ok) {
        throw new Error(`HTTP error, status = ${response.status}`);
      }
      return response.text();
    })
    .then((text) => {
      myArticle.innerText = text;
    })
    .catch((error) => {
      myArticle.innerText = `Error: ${error.message}`;
    });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/text)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/text)

## See also

- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
