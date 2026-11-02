---
title: 'MDN — Request: destination property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Request/destination
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8904d2684134f5d0d00f3d8194906eeea63e9fd3cd302cd551d243c4de069cfb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 486
---

# MDN — Request: destination property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioWorklet](Web-API-AudioWorklet--a1806abce5.md) · [Cache](Web-API-Cache--8ee2b05d75.md) · [EventSource](Web-API-EventSource--fdbc31ce4f.md) · [Navigator: sendBeacon() method](Web-API-Navigator-sendBeacon--f0f9338245.md) · [Request](Web-API-Request--770242b0f7.md) · [Request: Request() constructor](Web-API-Request-Request--407a86aee6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Request/destination) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/request/destination/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/request/destination/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Request.destination`

## Reference text

*[worker availability: see upstream page]*

The **`destination`** read-only property of the **[Request](Web-API-Request--770242b0f7.md)** interface returns a string describing the type of content being requested.

The string must be one of the `audio`, `audioworklet`, `document`, `embed`, `fencedframe`, `font`, `frame`, `iframe`, `image`, `json`, `manifest`, `object`, `paintworklet`, `report`, `script`, `sharedworker`, `speculationrules`, `style`, `text`, `track`, `video`, `worker` or `xslt` strings, or the empty string, which is the default value.

The `destination` is used by the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) to, for example, help determine which set of rules to follow for CORS purposes, or how to navigate any complicated code paths that affect how specific types of request get handled.

These destinations vary substantially in how they operate. Some are data receptacles, where the received data is stored for processing later. Others are script-based, in which case the received data is delivered to a script by calling it and passing the data along.
Script-based destinations include [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements, as well as any of the [Worklet](Web-API-Worklet--769d95ef3b.md)-based destinations (including subclasses like [AudioWorklet](Web-API-AudioWorklet--a1806abce5.md)), and the [Worker](Web-API-Worker--631c914a06.md)-based destinations, including [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) and [SharedWorker](Web-API-SharedWorker--7e151cc5c5.md).

## Value

A string which indicates the type of content the request is asking for. This type is much broader than the usual document type values (such as `"document"` or `"manifest"`), and may include contextual cues such as `"image"` or `"worker"` or `"audioworklet"`.

Possible values are:

- `""`
  - : The empty string is the default value, and is used for destinations that do not have their own value. This is the value when requests are made using the following APIs (among others):
    - [`<a ping>`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md)
    - [`<area ping>`](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md)
    - [Cache](Web-API-Cache--8ee2b05d75.md)
    - [EventSource](Web-API-EventSource--fdbc31ce4f.md)
    - [fetch()](Web-API-Window-fetch--920006feb5.md)
    - [navigator.sendBeacon()](Web-API-Navigator-sendBeacon--f0f9338245.md)
    - [WebSocket](Web-API-WebSocket--6fd54fcb38.md)
    - [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md)

- `"audio"`
  - : The target is audio data.
- `"audioworklet"`
  - : The target is data being fetched for use by an audio worklet.
- `"document"`
  - : The target is a document (HTML or XML).
- `"embed"`
  - : The target is embedded content.
- `"fencedframe"`
  - : The target is a [fenced frame](https://developer.mozilla.org/en-US/docs/Web/API/Fenced_frame_API).
- `"font"`
  - : The target is a font.
- `"image"`
  - : The target is an image.
- `"json"`
  - : The target is a JSON file.
- `"manifest"`
  - : The target is a manifest.
- `"object"`
  - : The target is an object.
- `"paintworklet"`
  - : The target is a paint worklet.
- `"report"`
  - : The target is a report.
- `"script"`
  - : The target is a script.
- `"serviceworker"`
  - : The target is a service worker.
- `"sharedworker"`
  - : The target is a shared worker.
- `"speculationrules"` *[experimental]*
  - : The target is a [speculation rules](Web-API-Speculation_Rules_API--f372be217e.md) JSON document.
- `"style"`
  - : The target is a style
- `"text"` *[experimental]*
  - : The target is a text file.
- `"track"`
  - : The target is an HTML [track](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md).
- `"video"`
  - : The target is video data.
- `"worker"`
  - : The target is a worker.
- `"xslt"`
  - : The target is an XSLT transform.

## Examples

In the following snippet, we create a new request using the [Request()](Web-API-Request-Request--407a86aee6.md) constructor (for an image file in the same directory as the script), then save the request's destination:

```js
const myRequest = new Request("flowers.jpg");
const myDestination = myRequest.destination; // returns the empty string by default
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Request/destination)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Request/destination)

## See also

- [ServiceWorker API](Web-API-Service_Worker_API--dd1581f80f.md)
- [HTTP access control (CORS)](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md)
- [HTTP](../web-http/Web-HTTP--b32a60486b.md)
