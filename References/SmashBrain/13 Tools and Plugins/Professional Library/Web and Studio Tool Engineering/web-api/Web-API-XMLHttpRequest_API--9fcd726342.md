---
title: MDN — XMLHttpRequest API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cf6af263beb412e8401b951a1fcd372e8885ad02c4babf0b17b9d1ad49701f4a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 363
---

# MDN — XMLHttpRequest API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Ajax](../glossary/Glossary-AJAX--9abe746ef4.md) · [Event](Web-API-Event--dafe6b375e.md) · [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) · [FormData](Web-API-FormData--8065b9d797.md) · [ProgressEvent](Web-API-ProgressEvent--76bc4dd6ff.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.XMLHttpRequest`
- spec-urls: `https://xhr.spec.whatwg.org/`

## Reference text

[MDN DefaultAPISidebar — XMLHttpRequest API](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API) *[worker availability: see upstream page]*

The **XMLHttpRequest API** enables web apps to make HTTP requests to web servers and receive the responses programmatically using JavaScript. This in turn enables a website to update just part of a page with data from the server, rather than having to navigate to a whole new page. This practice is also sometimes known as [AJAX](../glossary/Glossary-AJAX--9abe746ef4.md).

The [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) is the more flexible and powerful replacement for the XMLHttpRequest API. The Fetch API uses [promises](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) instead of events to handle asynchronous responses, integrates well with [service workers](Web-API-Service_Worker_API--dd1581f80f.md), and supports advanced aspects of HTTP such as [CORS](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md). For these reasons, the Fetch API is usually used in modern web apps instead of [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md).

## Concepts and usage

The central interface in the XMLHttpRequest API is [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md). To make an HTTP request:

1. Create a new `XMLHttpRequest` instance by calling its [constructor](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/XMLHttpRequest).
2. Initialize it by calling [XMLHttpRequest.open()](Web-API-XMLHttpRequest-open--b9a270df80.md). At this point you provide the URL for the request, the [HTTP method](../web-http/Web-HTTP-Reference-Methods--8deb07e25e.md) to use, and optionally, a username and password.
3. Attach event handlers to get the result of the request. For example, the [load](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/load_event) event is fired when the request has successfully completed, and the [error](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/error_event) event is fired in various error conditions.
4. Send the request by calling [XMLHttpRequest.send()](Web-API-XMLHttpRequest-send--52f4080449.md).

For an in-depth guide to the XMLHttpRequest API, see [Using XMLHttpRequest](Web-API-XMLHttpRequest_API-Using_XMLHttpRequest--69c00fe26a.md).

## Interfaces

- [FormData](Web-API-FormData--8065b9d797.md)
  - : An object representing [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) fields and their values, which can be sent to a server using [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) or [fetch()](Web-API-Window-fetch--920006feb5.md).
- [ProgressEvent](Web-API-ProgressEvent--76bc4dd6ff.md)
  - : A subclass of [Event](Web-API-Event--dafe6b375e.md) which is passed into the [progress](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/progress_event), and which contains information about how much of the request has been completed.
- [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md)
  - : Represents a single HTTP request.
- [XMLHttpRequestEventTarget](Web-API-XMLHttpRequestEventTarget--47f5af75d7.md)
  - : A superclass of both [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) and [XMLHttpRequestUpload](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestUpload), defining the events that are available in both of those interfaces.
- [XMLHttpRequestUpload](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestUpload)
  - : Represents the upload process for an HTTP upload. Provides events enabling code to track the progress of an upload.

## Examples

### Fetching JSON data from the server

In this example we fetch a JSON file from `https://raw.githubusercontent.com/mdn/content/main/files/en-us/_wikihistory.json`, adding event listeners to show the progress of the event.

#### HTML

```html
<div class="controls">
  <button class="xhr" type="button">Click to start XHR</button>
</div>

<textarea readonly class="event-log"></textarea>
```

```css hidden
.event-log {
  width: 25rem;
  height: 5rem;
  border: 1px solid black;
  margin: 0.5rem;
  padding: 0.2rem;
}

button {
  width: 12rem;
  margin: 0.5rem;
}
```

#### JavaScript

```js
const xhrButton = document.querySelector(".xhr");
const log = document.querySelector(".event-log");
const url =
  "https://raw.githubusercontent.com/mdn/content/main/files/en-us/_wikihistory.json";

function handleEvent(e) {
  log.textContent = `${log.textContent}${e.type}: ${e.loaded} bytes transferred\n`;
}

function addListeners(xhr) {
  xhr.addEventListener("loadstart", handleEvent);
  xhr.addEventListener("load", handleEvent);
  xhr.addEventListener("loadend", handleEvent);
  xhr.addEventListener("progress", handleEvent);
  xhr.addEventListener("error", handleEvent);
  xhr.addEventListener("abort", handleEvent);
}

xhrButton.addEventListener("click", () => {
  log.textContent = "";

  const xhr = new XMLHttpRequest();
  xhr.open("GET", url);
  addListeners(xhr);
  xhr.send();
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API)

## See also

- [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md)
