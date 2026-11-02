---
title: MDN — XMLHttpRequest
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8ee8ee7bc5eb7fa73d9c95b337405bd1cce6b11bbb062fd65c1c6c958cb32ef0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 590
---

# MDN — XMLHttpRequest

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [Document](Web-API-Document--50ea3a2869.md) · [EventSource](Web-API-EventSource--fdbc31ce4f.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) · [Using the Private State Token API](Web-API-Private_State_Token_API-Using--6df4178117.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XMLHttpRequest`

## Reference text

*[worker availability: see upstream page]*

`XMLHttpRequest` (XHR) objects are used to interact with servers. You can retrieve data from a URL without having to do a full page refresh. This enables a Web page to update just part of a page without disrupting what the user is doing.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest)

Despite its name, `XMLHttpRequest` can be used to retrieve any type of data, not just XML.

If your communication needs to involve receiving event data or message data from a server, consider using [server-sent events](Web-API-Server-sent_events--10884bcbe8.md) through the [EventSource](Web-API-EventSource--fdbc31ce4f.md) interface. For full-duplex communication, [WebSockets](Web-API-WebSockets_API--04504fba31.md) may be a better choice.

## Constructor

- [XMLHttpRequest()](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/XMLHttpRequest)
  - : The constructor initializes an `XMLHttpRequest`. It must be called before any other method calls.

## Instance properties

_This interface also inherits properties of [XMLHttpRequestEventTarget](Web-API-XMLHttpRequestEventTarget--47f5af75d7.md) and of [EventTarget](Web-API-EventTarget--2559768534.md)._

- [XMLHttpRequest.readyState](Web-API-XMLHttpRequest-readyState--af44db7795.md) *[read-only]*
  - : Returns a number representing the state of the request.
- [XMLHttpRequest.response](Web-API-XMLHttpRequest-response--22db6a9413.md) *[read-only]*
  - : Returns an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [Blob](Web-API-Blob--ebae84163e.md), a [Document](Web-API-Document--50ea3a2869.md), a JavaScript object, or a string, depending on the value of [XMLHttpRequest.responseType](Web-API-XMLHttpRequest-responseType--0a5b7d740f.md), that contains the response entity body.
- [XMLHttpRequest.responseText](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/responseText) *[read-only]*
  - : Returns a string that contains the response to the request as text, or `null` if the request was unsuccessful or has not yet been sent.
- [XMLHttpRequest.responseType](Web-API-XMLHttpRequest-responseType--0a5b7d740f.md)
  - : Specifies the type of the response.
- [XMLHttpRequest.responseURL](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/responseURL) *[read-only]*
  - : Returns the serialized URL of the response or the empty string if the URL is null.
- [XMLHttpRequest.responseXML](Web-API-XMLHttpRequest-responseXML--b1fdfa4daf.md) *[read-only]*
  - : Returns a [Document](Web-API-Document--50ea3a2869.md) containing the response to the request, or `null` if the request was unsuccessful, has not yet been sent, or cannot be parsed as XML or HTML. Not available in [Web Workers](Web-API-Web_Workers_API--375311b38e.md).
- [XMLHttpRequest.status](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/status) *[read-only]*
  - : Returns the [HTTP response status code](../web-http/Web-HTTP-Reference-Status--c471266999.md) of the request.
- [XMLHttpRequest.statusText](Web-API-XMLHttpRequest-statusText--81ffc56fcc.md) *[read-only]*
  - : Returns a string containing the response string returned by the HTTP server. Unlike [XMLHttpRequest.status](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/status), this includes the entire text of the response message (`"OK"`, for example).

    > [!NOTE]
    > According to the HTTP/2 specification [RFC Response Pseudo-Header Fields](https://www.rfc-editor.org/rfc/rfcResponse Pseudo-Header Fields.html), HTTP/2 does not define a way to carry the version or reason phrase that is included in an HTTP/1.1 status line.

- [XMLHttpRequest.timeout](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/timeout)
  - : The time in milliseconds a request can take before automatically being terminated.
- [XMLHttpRequest.upload](Web-API-XMLHttpRequest-upload--e934f75439.md) *[read-only]*
  - : A [XMLHttpRequestUpload](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestUpload) representing the upload process.
- [XMLHttpRequest.withCredentials](Web-API-XMLHttpRequest-withCredentials--7f29627b19.md)
  - : Returns `true` if cross-site `Access-Control` requests should be made using credentials such as cookies or authorization headers; otherwise `false`.

### Non-standard properties

- `XMLHttpRequest.mozAnon` *[read-only]* [Upstream template: Non-standard_Inline]
  - : A boolean. If true, the request will be sent without cookie and authentication headers.
- `XMLHttpRequest.mozSystem` *[read-only]* [Upstream template: Non-standard_Inline]
  - : A boolean. If true, the same origin policy will not be enforced on the request.

## Instance methods

- [XMLHttpRequest.abort()](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/abort)
  - : Aborts the request if it has already been sent.
- [XMLHttpRequest.getAllResponseHeaders()](Web-API-XMLHttpRequest-getAllResponseHeaders--9aae280bc6.md)
  - : Returns all the response headers, separated by [CRLF](https://developer.mozilla.org/en-US/docs/Glossary/CRLF), as a string, or `null` if no response has been received.
- [XMLHttpRequest.getResponseHeader()](Web-API-XMLHttpRequest-getResponseHeader--79a3829e26.md)
  - : Returns the string containing the text of the specified header, or `null` if either the response has not yet been received or the header doesn't exist in the response.
- [XMLHttpRequest.open()](Web-API-XMLHttpRequest-open--b9a270df80.md)
  - : Initializes a request.
- [XMLHttpRequest.overrideMimeType()](Web-API-XMLHttpRequest-overrideMimeType--9019a19f73.md)
  - : Overrides the MIME type returned by the server.
- [XMLHttpRequest.send()](Web-API-XMLHttpRequest-send--52f4080449.md)
  - : Sends the request. If the request is asynchronous (which is the default), this method returns as soon as the request is sent.
- [XMLHttpRequest.setAttributionReporting()](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/setAttributionReporting) *[secure context required]* *[deprecated]* [Upstream template: non-standard_inline]
  - : Indicates that you want the request's response to be able to register an attribution source or trigger event.
- [XMLHttpRequest.setPrivateToken()](Web-API-XMLHttpRequest-setPrivateToken--82cd880c17.md) *[experimental]*
  - : Adds [private state token](Web-API-Private_State_Token_API-Using--6df4178117.md) information to an `XMLHttpRequest` call, to initiate private state token operations.
- [XMLHttpRequest.setRequestHeader()](Web-API-XMLHttpRequest-setRequestHeader--ce32961a15.md)
  - : Sets the value of an HTTP request header. You must call `setRequestHeader()` after [open()](Web-API-XMLHttpRequest-open--b9a270df80.md), but before [send()](Web-API-XMLHttpRequest-send--52f4080449.md).

## Events

_This interface also inherits events of [XMLHttpRequestEventTarget](Web-API-XMLHttpRequestEventTarget--47f5af75d7.md)._

- [readystatechange](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/readystatechange_event)
  - : Fired whenever the [readyState](Web-API-XMLHttpRequest-readyState--af44db7795.md) property changes.
    Also available via the `onreadystatechange` event handler property.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest)

## See also

- [XMLSerializer](Web-API-XMLSerializer--bed5291999.md): Serializing a DOM tree into XML
- [Using XMLHttpRequest](Web-API-XMLHttpRequest_API-Using_XMLHttpRequest--69c00fe26a.md)
- [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md)
